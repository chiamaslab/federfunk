"""Install selected, reviewed FederFunk illustrations and their credits for offline use."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import tempfile
import urllib.request

import artwork_packs as packs

# FederFunk Naturalist artwork v1.0.0. Never follow a moving branch or a URL
# supplied by a species label. The pinned manifest binds the individual PNGs.
REVISION = "a1d6b5e393c46edb8c0bf699e4682ebf99b33eb4"
BASE = f"https://raw.githubusercontent.com/chiamaslab/federfunk-artwork/{REVISION}/"
DOCUMENTS = {
    "manifest.json": "4dd4953836fc990b8bc2f3a583fd7cbe0834c83e5a190eada5964ff0e703bc3e",
    "CREDITS.txt": "233ce04a87348b02467f3575b43029bf2e88407999343d97aff458e9e4836d89",
    "LICENSE.md": "c913ace3e58d98ba7e55e7ef5716c5dd706f4f1b6431b0426f8f5dbc8c1db107",
    "MIT.txt": "208c455eaac1097f5a38165cd93f9d114754c6cb7658661d579bb0202e6bf7b7",
    "species.json": "0e754e138bf79eaf153c2335abe95955e0ee0ff2e7c16a95d3d52c8a9a941684",
}


def _path(root, relative):
    path = packs._safe(root, relative)
    if path != root / relative:
        raise ValueError("Artwork library paths must not contain symlinks")
    return path


def _read(path, sha):
    if path.is_file() and path.stat().st_size <= packs.MAX_BYTES:
        with path.open("rb") as source:
            data = source.read(packs.MAX_BYTES + 1)
        if len(data) <= packs.MAX_BYTES and packs._digest(data) == sha:
            return data
    return None


def _records(data):
    manifest = json.loads(data)
    entries = manifest["assets"]
    if (manifest["schema_version"] != 1 or not 1 <= len(entries) <= 256
            or len({a["id"] for a in entries}) != len(entries)):
        raise ValueError("Unexpected artwork catalogue")
    for a in entries:
        review = a["review"]
        if (a["group"] not in ("bats", "birds") or "/" in a["id"]
                or a["file"] != f'{a["group"]}/{a["id"]}.png'
                or review["status"] != "reviewed" or review["reviewed_sha256"] != a["sha256"]
                or review["reviewed_pixel_sha256"] != a["pixel_sha256"]
                or not all(a.get(k) for k in ("scientific_name", "credit_title", "attribution",
                                              "source_url", "rights", "rights_url", "changes"))
                or (a["rights"] == "MIT" and not a.get("license_notice"))):
            raise ValueError("Missing artwork review or credit")
    return entries


def _verify_png(data, entry):
    image = packs._image(data, entry, "PNG")
    if image.getchannel("A").getextrema() != (0, 255):
        raise ValueError("Expected a transparent illustration")
    for key in ("attribution", "rights", "rights_url", "changes", "source_url", "license_notice",
                "credit_title", "attribution_url", "upstream_url", "contribution_rights_url"):
        if entry.get(key) and image.info.get(key) != entry[key]:
            raise ValueError(f"Missing or incorrect embedded credit in {entry['file']}")


def install(cache_root=None, *, species=(), bats=False, all_images=False, collection=None,
            source_directory=None):
    """Cache exact matches, reusing verified files and replacing files atomically."""
    if sum(map(bool, (species, bats, all_images, collection))) != 1:
        raise ValueError("Select a species list, bats, one collection or all illustrations")
    root = packs.cache_directory(cache_root)
    if root.is_relative_to(Path(__file__).resolve().parent.parent):
        raise ValueError("Artwork must be cached outside the repository")
    library = _path(root, f"library/{REVISION}")
    source = Path(source_directory).expanduser().resolve() if source_directory else None
    opener = urllib.request.build_opener(packs._NoRedirect())

    def fetch(name, sha, entry=None):
        target = _path(library, name)
        cached = _read(target, sha)
        if cached is not None:
            return cached
        if source is not None:
            data = _read(_path(source, name), sha)
        else:
            request = urllib.request.Request(BASE + name, headers={"User-Agent": "FederFunk-Naturalist/1"})
            with opener.open(request, timeout=30) as response:
                data = response.read(packs.MAX_BYTES + 1)
        if not data or len(data) > packs.MAX_BYTES or packs._digest(data) != sha:
            raise ValueError(f"Unexpected size or checksum for {name}")
        if entry is not None:
            _verify_png(data, entry)
        packs._cache_parent(root, target)
        temporary = tempfile.NamedTemporaryFile(dir=target.parent, delete=False)
        path = Path(temporary.name)
        try:
            with temporary:
                temporary.write(data)
            path.chmod(0o644)
            path.replace(target)
        finally:
            path.unlink(missing_ok=True)
        return data

    entries = _records(fetch("manifest.json", DOCUMENTS["manifest.json"]))
    missing = set(species) - {a["scientific_name"] for a in entries}
    if missing:
        raise ValueError("No reviewed illustration for " + ", ".join(sorted(missing)))
    chosen = [a for a in entries if all_images or (bats and a["group"] == "bats")
              or a["scientific_name"] in species or (collection and a.get("source_collection") == collection)]
    if not chosen:
        raise ValueError("No matching artwork in this release")
    # All notices are small. Keep the complete, verifiable credit ledger even
    # for partial installs, before making any of the images available.
    for name, sha in DOCUMENTS.items():
        if name != "manifest.json":
            fetch(name, sha)
    for a in chosen:
        fetch(a["file"], a["sha256"], a)
    return len(chosen)


def installed(root):
    """Read only verified local files. A damaged library cannot hide older packs."""
    root = packs.cache_directory(root)
    try:
        library = _path(root, f"library/{REVISION}")
        if not library.is_dir():
            return {}
        manifest = None
        for name, sha in DOCUMENTS.items():
            data = _read(_path(library, name), sha)
            if data is None:
                return {}
            if name == "manifest.json":
                manifest = data
        entries = _records(manifest)
    except (OSError, ValueError, KeyError, RuntimeError):
        return {}
    found = {}
    for a in entries:
        try:
            path = _path(library, a["file"])
            # The locked file hash includes every embedded notice and pixel.
            if _read(path, a["sha256"]) is None:
                continue
            found[a["id"]] = dict(a, pack_id=a.get("source_collection", "federfunk-artwork"),
                                  pack_revision=a.get("source_revision", REVISION),
                                  library_revision=REVISION, _resolved_path=str(path), _cache_root=str(library))
        except (OSError, ValueError, RuntimeError):
            continue
    return found


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--species", nargs="+", help="Exact scientific names, one quoted name per species")
    selection.add_argument("--all", dest="all_images", action="store_true", help="All bird and bat illustrations")
    selection.add_argument("--bats", action="store_true", help="Bat illustrations only")
    parser.add_argument("--cache-root", help="Use the same external artwork cache as the companion")
    parser.add_argument("--source-directory", help="Read an extracted full release instead of using GitHub")
    args = parser.parse_args()
    try:
        count = install(args.cache_root, species=args.species or (), bats=args.bats, all_images=args.all_images,
                        source_directory=args.source_directory)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Artwork install failed. {error}\n")
    print(f"Verified {count} illustrations with credits in {packs.cache_directory(args.cache_root) / 'library' / REVISION}")
