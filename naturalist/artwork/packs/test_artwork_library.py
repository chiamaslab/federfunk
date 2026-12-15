"""A tiny offline release exercises the real installer without checking in images."""
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image, PngImagePlugin

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import artwork_library as library
import artwork_packs as packs
import render


class LibraryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.cache = Path(temp.name) / "cache"
        self.directory = self.cache / "library" / library.REVISION
        self.source = Path(temp.name) / "source"
        self.files = {name: name.encode() for name in library.DOCUMENTS}
        pack = next(p for p in packs.registered_packs() if p["id"] == packs.BAT_FLIGHT_ID)
        bat = dict(pack["assets"][0], source_collection=pack["id"], source_revision=pack["revision"])
        bird = json.loads((packs.REGISTRY.parents[1] / "manifest.json").read_text())["assets"][0]
        bird.update(prior_file_sha256=bird["sha256"], attribution="Example artist", changes="Test crop",
                    rights="MIT", license_notice="Test notice", rights_url="https://example.org/license")
        self.entries = [bird, bat]
        for a, group in zip(self.entries, ("birds", "bats")):
            # A small transparent format fixture with the release's metadata contract.
            image = Image.new("RGBA", (12, 12))
            image.putpixel((6, 6), (44, 52, 54, 255))
            a.update(group=group, file=f"{group}/{a['id']}.png", credit_title=a["title"],
                     width=12, height=12, pixel_sha256=packs._digest(image.tobytes()))
            info = PngImagePlugin.PngInfo()
            for key in ("credit_title", "source_url", "attribution", "attribution_url", "rights", "rights_url",
                        "changes", "license_notice"):
                if key in a:
                    info.add_itxt(key, a[key])
            buffer = io.BytesIO()
            image.save(buffer, "PNG", pnginfo=info)
            self.files[a["file"]] = buffer.getvalue()
            a["sha256"] = packs._digest(buffer.getvalue())
            a["review"] = dict(status="reviewed", reviewed_sha256=a["sha256"],
                               reviewed_pixel_sha256=a["pixel_sha256"])
        self.files["manifest.json"] = json.dumps(dict(schema_version=1, assets=self.entries)).encode()
        self.pins = {key: packs._digest(self.files[key]) for key in library.DOCUMENTS}
        pins = patch.object(library, "DOCUMENTS", self.pins)
        pins.start()
        self.addCleanup(pins.stop)
        self.requests = []

        def open_fixture(request, timeout):
            self.assertTrue(request.full_url.startswith(library.BASE))
            name = request.full_url.removeprefix(library.BASE)
            self.requests.append(name)
            return io.BytesIO(self.files[name])

        network = patch.object(packs.urllib.request.OpenerDirector, "open", side_effect=open_fixture)
        network.start()
        self.addCleanup(network.stop)

    def test_selective_download_then_offline_reload_and_pack_coexistence(self):
        bird, bat = self.entries
        self.assertEqual(library.install(self.cache, species=[bat["scientific_name"]]), 1)
        self.assertEqual(set(self.requests), set(self.pins) | {bat["file"]})
        self.assertEqual(packs.install_pack("salt-lake-bats-reviewed", self.cache), 4)
        self.requests.clear()
        self.assertEqual(library.install(self.cache, bats=True), 1)
        self.assertEqual(len(packs.load_pack_assets(self.cache)), 5)
        self.assertEqual(self.requests, [])
        self.assertEqual(library.install(self.cache, all_images=True), 2)
        self.assertEqual(self.requests, [bird["file"]])
        self.requests.clear()
        assets = render.catalogue(pack_directory=self.cache)
        self.assertEqual(len(assets), 30)
        self.assertEqual(assets[0]["id"], bird["id"])
        self.assertEqual(assets[0]["license_notice"], "Test notice")
        self.assertEqual(assets[-1]["scientific_name"], bat["scientific_name"])
        self.assertNotIn(str(self.cache), json.dumps(packs.public_asset(assets[0])))
        self.assertEqual(self.requests, [])

    def test_missing_species_or_unreviewed_art_never_substituted(self):
        with self.assertRaisesRegex(ValueError, "No reviewed"):
            library.install(self.cache, species=["Myotis volans"])
        self.assertEqual(self.requests, ["manifest.json"])
        self.entries[0]["review"]["status"] = "pending"
        with self.assertRaisesRegex(ValueError, "review"):
            library._records(json.dumps(dict(schema_version=1, assets=self.entries)))

    def test_bad_hashes_and_missing_notices_fail_closed_and_repair(self):
        bird, bat = self.entries
        self.files[bat["file"]] += b"bad"
        with self.assertRaisesRegex(ValueError, "checksum"):
            library.install(self.cache, all_images=True)
        self.assertFalse((self.directory / bat["file"]).exists())
        original = (self.directory / bird["file"]).read_bytes()
        self.assertEqual(original, self.files[bird["file"]])
        self.files[bat["file"]] = self.files[bat["file"]][:-3]
        library.install(self.cache, all_images=True)
        (self.directory / "MIT.txt").write_bytes(b"damaged")
        self.assertFalse(library.installed(self.cache))
        (self.directory / bat["file"]).write_bytes(b"damaged")
        self.requests.clear()
        library.install(self.cache, all_images=True)
        self.assertEqual(self.requests, ["MIT.txt", bat["file"]])
        self.assertEqual(len(library.installed(self.cache)), 2)
        with self.assertRaisesRegex(ValueError, "embedded credit"):
            library._verify_png(original, dict(bird, license_notice="different"))

    def test_full_offline_import_and_path_confinement(self):
        for name, data in self.files.items():
            path = self.source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.assertEqual(library.install(self.cache, all_images=True, source_directory=self.source), 2)
        self.assertEqual(self.requests, [])
        with self.assertRaisesRegex(ValueError, "outside"):
            library.install(packs.REGISTRY.parent, all_images=True)
        linked = self.cache.parent / "linked"
        linked.mkdir()
        (linked / "library").symlink_to(self.source, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "escapes|symlink"):
            library.install(linked, bats=True)
        self.files["manifest.json"] += b"bad"
        with self.assertRaisesRegex(ValueError, "checksum"):
            library.install(self.cache.parent / "other", bats=True)


if __name__ == "__main__":
    unittest.main()
