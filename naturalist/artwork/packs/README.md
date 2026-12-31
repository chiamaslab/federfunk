# Optional reviewed artwork packs

The [illustration library downloader](../../README.md#download-the-reviewed-illustration-library)
can fetch reviewed, ready-to-use PNGs for all these packs together or by
scientific name. The commands below remain available for individual packs.
For each image the companion uses a verified library copy first, with
stable IDs and the same species and variant order.

`registry.json` is a small reviewed allowlist, not an automatic import of an
upstream collection. The first pack contains nine individual birds from
Fugleramme, pinned to commit `33b943b41222b980f7bde913f3453028ea401fe7`:
Common Nighthawk, Common Raven, Steller's Jay, Belted Kingfisher, House Sparrow,
Cooper's Hawk, Northern Flicker, House Finch and Western Tanager.

Each cutout was compared on white against its complete historical source plate
on 2026-10-14. Review records identify the figure, pose, retained perch, known
limitations, source-file SHA-256 and decoded RGBA SHA-256. The upstream images
contain existing digital restoration and pale paper halos. The source download
preserves those pixels. Some figures have separately reviewed bird-only edits
for display, described below. Paired Peregrine Falcon,
Mourning Dove and White-breasted Nuthatch images were reviewed and excluded from
this pack because one entry should represent one bird silhouette. The Northern
Flicker depicts the yellow-shafted form, without asserting local subspecies.

Upstream pack images are cached outside this repository. Install explicitly from the
`naturalist` directory:

```sh
.venv/bin/python artwork_packs.py fugleramme-classic-reviewed
```

The default cache is `~/.cache/federfunk/artwork-packs`; override with
`FEDERFUNK_ARTWORK_PACK_CACHE` or `--cache-root /tmp/federfunk-artwork-packs`.
The renderer and dashboard must use the same cache root. Installation opts in;
remove the pack's external cache directory to uninstall it. The dashboard does
not run downloads. A missing pack simply adds no variants; corrupt entries are
not selectable and the status reports a partial or missing installation.

An existing upstream checkout may be used with `--source-directory PATH`.
Only the nine registered bird image paths are read. No upstream program,
configuration or install script runs. The downloader accepts a fixed GitHub
host and exact commit, refuses redirects, limits each download to 8 MB and each
decoded image to 8 million pixels, and validates format, dimensions and hashes.
Verified WebP pixels are converted losslessly to PNG with credit metadata and
written atomically outside the repository. The source-file hash binds the
download; the RGBA hash binds the resulting PNG independent of encoder version.

## Attribution and reuse

The historical originals and the prepared cutouts have distinct rights.
Fugleramme offers these edited cutouts under **CC BY-SA 4.0**. Keeping their
files outside this repository does not remove attribution or share-alike
requirements. Per-image records retain the artist, digitizer/institution,
Fugleramme editor credit, source and license links, and change notices. The
Audubon courtesy credit and rawpixel credit are retained where applicable.
Credits belong with the dashboard and exported artwork metadata. Distributing
an adapted image must preserve the applicable CC BY-SA terms; this does not
change the license of unrelated application code.

Sources: [pinned upstream attribution](https://github.com/arnegiacomo/fugleramme/blob/33b943b41222b980f7bde913f3453028ea401fe7/assets/artwork/classic/ATTRIBUTION.md),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Audubon source-plate cutouts

`audubon-public-domain-reviewed.json` is a separate optional collection made
directly from two public-domain University of Pittsburgh scans on Wikimedia
Commons. Plate 180 supplies two Pine Siskins (historically "Pine Finch");
plate 233 supplies three Soras. These are our own traced excerpts from the
original scans, with source identification and individual visual reviews.
They do not import Fugleramme's edited artwork or inherit its editing credits.

```sh
.venv/bin/python artwork_packs.py audubon-public-domain-reviewed
```

The source pack stores provenance and vector contours in Git. The installer downloads
the two hash-pinned original JPEG plates into the external cache, then applies
`audubon-contours.json` using `contour_artwork.py`. It changes alpha, bounding
crop and final image size only. The original pigments, poses and visible
anatomy remain; hidden feathers or toes are not reconstructed. The Pine
Siskins retain the cones held by their toes. Bird-only sizing excludes those
cones and any retained ground or vegetation. After verification the display
can apply the separate reviewed Sora repair described below.

For an existing download, `--source-directory PATH` reads `8756366.jpg` and
`8775325.jpg`. The originals total about 117 MB; allow at least 1 GB of available
memory while preparing them. The installer bounds downloads to 80 MB per source
and 200 million pixels, verifies source hashes and dimensions, and checks each
result against its reviewed RGBA hash before publishing. Normal dashboard
operation reads only the small prepared PNGs and never downloads the plates.

Figure labels follow the original captions: Pine Siskin upper female #2 and
lower male #1; Sora left female #2, centre male #1 and right young #3. Choosing
one of these variants makes no claim about the sex or age of a recorded bird.
Daily selection remains stable for a date; an explicit dashboard choice wins.
Known source occlusions are recorded with each variant, including the female
Sora's rear outline behind the male's tail.

Source and rights records: [Pine Finch, plate 180](https://commons.wikimedia.org/wiki/File:180_Pine_Finch.jpg),
[Sora or Rail, plate 233](https://commons.wikimedia.org/wiki/File:233_Sora_or_Rail.jpg).
Credits remain in the dashboard and PNG metadata, without a footer on the print.

## Reviewed North American expansion

`fugleramme-north-america-reviewed.json` adds 30 exact-name species selected
from the station's all-history BirdNET-Go summary. It is pinned to Fugleramme
commit `4c41f772a0574e4348f6ff722b1acf97d536fc8b`. Each decoded image is bound by
both its source-file and RGBA pixel hashes and retains its historical source
link, artist group, attribution, rights and dated review.

The admitted choices were inspected individually at full size and together on
paper. A later review found a second bird in the Black-crowned Night Heron
source. The display adaptation isolates the foreground adult. The pack uses
single-bird alternatives for Barn Swallow, Common Loon, Pine Grosbeak, Bushtit,
Greater White-fronted Goose and Peregrine Falcon. Mourning Dove, Say's Phoebe
and White-throated Sparrow remain missing because their reviewed upstream
choices still contain multiple birds. American Barn Owl, Green-winged Teal and
Mangrove Yellow Warbler remain taxonomy holds rather than artwork substitutions.

Install explicitly from the `naturalist` directory:

```sh
.venv/bin/python artwork_packs.py fugleramme-north-america-reviewed
```

The prepared cutouts are Fugleramme edits licensed CC BY-SA 4.0. Historical
source works and institutions are recorded per image; the pack-level source and
attribution links are pinned to the same upstream commit.

## Bird-only adaptations

The Brown Creeper, Greater White-fronted Goose and Ring-necked Pheasant
were isolated on 2026-10-27. On 2026-12-30 the perched Common Raven lost its
log and leaves, and the Wild Turkey lost its ground and vegetation. Parts
of the turkey's toes behind the leaves were reconstructed. The flying
Raven is a separate illustration and remains unchanged.

The second review on 2026-12-30 removed scenery from the Black-crowned Night
Heron, Broad-tailed Hummingbird, Common Loon, Peregrine Falcon and Tundra Swan.
It also removed prominent perches from 17 drawings. The built-in image editor
reconstructed some toes and feather details where wood or foliage obscured the
bird. Fine markings and colors can vary from the historical prints.

Another review on 2026-12-30 cleaned the edges of the Audubon American Crow
and leaning male House Finch, the Brooks male Lesser Goldfinch, the Pine
Grosbeak, Ruby-crowned Kinglet and Violet-green Swallow. The walking female
Sora uses plate 233 as a reference for the reconstructed lower bill and throat.
These seven AI-assisted edits preserve the original selection IDs.

The Audubon male Western Tanager also received an AI-assisted edit on
2026-12-30. We removed the cream border and twig and reconstructed the
toes. The singing male by Fuertes remains unchanged.

Both registries include the exact prompts, original and edited checksums,
change notices and dated visual reviews. The PNGs in `edits/` carry credits.

- `support-removals-reviewed.json` records 30 adaptations of Fugleramme
  illustrations under CC BY-SA 4.0 and one edit of the public-domain Sora.
- `bundled-support-removals-reviewed.json` records the Mountain Chickadee by
  Fuertes, Great Horned Owl and American Crow by Audubon, and Lesser Goldfinch
  by Allan Brooks. The Brooks scan retains its CC BY 2.0 credit to the
  Biodiversity Heritage Library and Smithsonian Libraries. These four edits
  work with either the original bundled files or the credited library.

CC BY 4.0 covers original contributions to the Sora and bundled cutouts.
Their historical source illustrations remain in the public domain.

Installing the original source pack still opts in. The read path verifies each
unchanged source image and then uses its reviewed adaptation under the same
stable asset ID, preserving saved artwork selections and catalogue counts.
For a downloaded library, only a file matching the adaptation's recorded
`input_sha256` receives the replacement. Previously corrected files and
other releases with different pixels keep their own artwork and credits.
Unrelated images remain unchanged. The original cache is retained, and a
missing, corrupt or mismatched adaptation is excluded from selection. The
dashboard and exported artwork credits disclose the editing method and retain
the original artist, source and share-alike terms.

The source for the Ring-necked Pheasant shows a left-facing male and a
background female. The displayed adaptation contains the foreground male alone.

## Flying-bird illustrations

`habird-flight-reviewed.json` adds eleven native transparent flight poses from
the AvianVisitors / HABirdDashboard illustration family matched in the owner's
reference photo: Black-capped Chickadee, Red-breasted Nuthatch, House Finch,
Song Sparrow, Canyon Wren, Common Raven, American Crow, Great Horned Owl,
Hermit Thrush, Mourning Dove and Cooper's Hawk. These are **upstream
AI-generated Japanese-print-style illustrations**, not historical plates.
The existing drawings and the owner's selection mode remain available.

The selected source is HABirdDashboard commit
`3f3e2e78aa6537a58a51df05ac4b34dcdb118733`. Its README explicitly licenses both
code and artwork under MIT with the agreement of Teddy Warner and contributors.
The separate AvianVisitors repository still states CC BY-NC-SA; this pack uses
the explicitly MIT-licensed HABirdDashboard distribution. Each entry includes
the pinned source, attribution, full MIT copyright/permission notice, file
and RGBA hashes, and a dated visual review. Native color and alpha pixels are
unchanged; the installer adds attribution/licence metadata only. No upstream
code, species-label list, taxonomy table or generation pipeline is imported.

```sh
.venv/bin/python artwork_packs.py habird-flight-reviewed
```

Scientific names match the station's reported labels. Flight and sex variants
are artistic choices, never conclusions drawn from detection confidence.
The reviewed Mountain Chickadee candidate was rejected because it lacked the
diagnostic white eyebrow. This is an eleven-figure review, not approval of the
whole upstream collection. Only reviewed native PNGs with transparent alpha
are admitted; source images stay in the external pack cache.

Source and terms: [pinned artwork](https://github.com/adamoberley/HABirdDashboard/tree/3f3e2e78aa6537a58a51df05ac4b34dcdb118733/avian/assets/illustrations),
[credits and artwork licence](https://github.com/adamoberley/HABirdDashboard/blob/3f3e2e78aa6537a58a51df05ac4b34dcdb118733/README.md#credits--license),
[MIT notice](https://github.com/adamoberley/HABirdDashboard/blob/3f3e2e78aa6537a58a51df05ac4b34dcdb118733/LICENSE).

## Salt Lake area bats

`salt-lake-bats-reviewed.json` adds Little Brown Bat (*Myotis lucifugus*),
Hoary Bat (*Lasiurus cinereus*), Big Brown Bat (*Eptesicus fuscus*), and
Mexican/Brazilian Free-tailed Bat (*Tadarida brasiliensis*). These species are
documented in the [Antelope Island mammal list](https://stateparks.utah.gov/parks/antelope-island/park-mammals/).
Artwork availability does not add a detection or change the station's labels.
Only an exact scientific-name match selects an image.

```sh
.venv/bin/python artwork_packs.py salt-lake-bats-reviewed
```

The four prepared PNGs in `edits/bats/` are **AI-assisted extractions from
public-domain historical illustrations**, made with the built-in image editor
on 2026-11-08. They are not untouched source-pixel crops. Each record stores
the complete edit prompt, source URL and SHA-256, prepared file and RGBA
hashes, taxonomy evidence, limitations, and a dated individual visual review.
The installer verifies all four local files before publishing any, embeds
their credits in the external cache, and performs no network download.
The content revision is SHA-256 of the ordered prepared-file hashes.

Seton's 1898 *Four-footed Americans and their kin* supplies the Little Brown
Bat. De Kay's 1842 *Zoology of New York*, plate 2, supplies the Hoary Bat
(lower figure 2, historically *Vespertilio pruinosus*) and Big Brown Bat
(upper figure 1, historically the Carolina Bat, *V. carolinensis*). The
historical synonym mappings have separate museum/species-account evidence.
Both De Kay figures retain the source's foreshortened, fading right wing;
missing portions were not extended. The complete *Nyctinomus brasiliensis*
figure in University of Amsterdam's Iconographia Zoologica scan
`UBA01 IZ20800059` supplies the free-tailed bat, with both wing tips and its
projecting tail. Separate head/skull diagrams are excluded.

A Fuertes candidate captioned "Hoary Bat" was rejected: the 1918 book's
erratum explicitly identifies it as Little Brown Bat. A clipped 1847
free-tailed figure and an overlapping Fuertes group were also rejected.
The original downloaded scans are retained in the ignored preparation
archive; their institutional URLs and exact hashes remain in the registry.
The daily direction option and Original/Mirrored overrides also apply to
these illustrations. No bat recording or historical print is synthesized.

### Five additional Utah bats in flight

The separate [flight pack](utah-bats-flight-reviewed.json) contains five
original **AI-generated** illustrations in the style of hand-colored engravings.
Each is a single animal on transparent alpha. The four historical images keep
their existing IDs, revision and cache. Install either or both packs and
restart the companion once, using the same cache as the service.

```sh
.venv/bin/python artwork_packs.py utah-bats-flight-reviewed
```

| Display name | Exact regional classifier label | Field marks and species sources |
| --- | --- | --- |
| Yuma Myotis | *Myotis yumanensis* | [National Park Service](https://www.nps.gov/articles/000/yuma-myotis-bat.htm) |
| Western Small-footed Myotis | *Myotis ciliolabrum* | [Texas Parks and Wildlife](https://tpwd.texas.gov/huntwild/wild/species/westsmfoot/) |
| Western Red Bat | *Lasiurus blossevillii* | [Saguaro National Park](https://www.nps.gov/sagu/learn/nature/bats.htm) |
| California Myotis | *Myotis californicus* | [Texas Parks and Wildlife](https://tpwd.texas.gov/huntwild/wild/species/calmyotis/) |
| Spotted Bat | *Euderma maculatum* | [Texas Parks and Wildlife](https://tpwd.texas.gov/huntwild/wild/species/spotted/) |

The [Rocky Mountain Bat Hub](https://cnhp.colostate.edu/rmbh/bats/) uses the
regional Western Red Bat label above. The [Mammal Diversity Database](https://www.mammaldiversity.org/taxon/1005582/)
recognizes the North American species as *Lasiurus frantzii* following a split.
The record preserves the regional model's label and documents the newer name.
No global synonym or cross-species fallback is applied.

The five studies were generated from text. Species accounts informed the
prompts and visual review. The registry records the original file hashes,
prompts, field references, reviews and decoded pixel hashes. The installer
downloads the [credited PNGs](https://github.com/chiamaslab/federfunk-artwork/tree/v1.0.0/bats)
from the pinned library or imports them from an extracted full release with
`--source-directory`. The distributed files have the same pixels as the
originals. FederFunk Naturalist (chiamaslab) shares any rights it holds in
these studies under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Poses, proportions and markings are illustrative.
Use the recordings and independent evidence to assess a detection.

## API and checks

`load_pack_assets(cache_root)` returns verified installed assets only;
`asset_path(asset, bundled_dir)` resolves either kind of image;
`public_asset(asset)` removes private filesystem paths before serialization;
`packs_status(cache_root)` returns dashboard-safe installation information.
None of these read APIs downloads files.

```sh
.venv/bin/python -m unittest discover -s artwork/packs -p 'test_*.py'
```
