<h1 align="center">FederFunk</h1>

<p align="center"><em>Heard Today</em> &nbsp;·&nbsp; A color E Ink picture frame for the birds you hear outside.</p>

<h3 align="center">
  <a href="https://chiamaslab.github.io/federfunk/">Build instructions (HTML)</a>
  &nbsp; · &nbsp;
  <a href="https://chiamaslab.github.io/federfunk/Heard-Today-Build-Guide.pdf">Printable guide (PDF)</a>
</h3>

<p align="center">
  <a href="docs/build/shelf.jpg"><img src="docs/build/shelf.jpg" width="32%" alt="The finished Heard Today frame on a shelf by the window"></a>
  <a href="docs/build/front.jpg"><img src="docs/build/front.jpg" width="32%" alt="Close-up of the illustrated E Ink display and hand-cut mat"></a>
  <a href="docs/build/back.jpg"><img src="docs/build/back.jpg" width="32%" alt="The ESP32-S3 board, ribbon cable and rechargeable battery on the back"></a>
</p>

A house finch sings outside. A microphone picks up its call,
[BirdNET-Go](https://github.com/tphakala/birdnet-go) identifies it, and FederFunk
adds a drawing of the finch to today’s picture. The more often a bird is heard,
the larger its illustration can grow.

The battery-powered frame checks for updates over Wi-Fi. The picture stays
visible while the frame sleeps.

## Build your own

1. [Start the server](https://chiamaslab.github.io/federfunk/#server) on the Raspberry Pi or computer running BirdNET-Go.
2. [Set up the display](https://chiamaslab.github.io/federfunk/#display) and check that the picture appears on the 13.3-inch color E Ink screen.
3. [Cut the mat and fit the frame](https://chiamaslab.github.io/federfunk/#frame). A 9 × 12 inch frame worked well for this build. Go larger for a wider mat.

From your phone, you can [show bird names](https://chiamaslab.github.io/federfunk/#names),
change the layout and [check battery life](https://chiamaslab.github.io/federfunk/#battery).

<p align="center">
  <a href="https://chiamaslab.github.io/federfunk/#names"><img src="docs/build/names.png" width="480" alt="Dashboard preview with names below a chickadee, a waxwing and a finch"></a>
</p>

---

<!-- Keep links from earlier printed guides near the firmware reference. -->
<a name="quick-start"></a><a name="quick-start-without-an-agent"></a><a name="select-the-display"></a><a name="large-display-wiring"></a><a name="troubleshooting"></a>
[Firmware reference](docs/firmware.md) · [Dashboard guide](naturalist/README.md) · [Illustration gallery](https://chiamaslab.github.io/federfunk-artwork/) · [Markdown build guide](docs/build-instructions.md)

Based on [Thomas Schmid’s FederFunk](https://github.com/tschmid/federfunk).
