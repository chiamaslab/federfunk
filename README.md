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

A house finch sings outside. At the next update, a drawing of the finch joins
today’s picture. A chickadee calls a little later and appears alongside it.
The more often the microphone picks up a species, the larger its drawing can grow.

## How a call becomes a picture

[![A microphone feeds BirdNET-Go. The FederFunk server turns the detections into a picture. A battery-powered ESP32-S3 fetches it over Wi-Fi and updates the E Ink screen.](docs/build/how-it-works.svg)](https://chiamaslab.github.io/federfunk/build/how-it-works.svg)

**At the listening station**, [BirdNET-Go](https://github.com/tphakala/birdnet-go)
identifies calls from the microphone. FederFunk matches each species to a
[historical illustration](https://chiamaslab.github.io/federfunk-artwork/)
and arranges the day’s picture. Both programs can run on the same Raspberry Pi
or in a Linux container.

**On the back of the frame**, a small Wi-Fi board called the ESP32-S3 wakes up,
reports the battery level and checks for a new picture. It updates the screen
when the picture changes, then goes back to sleep. E Ink keeps the picture
visible between updates.

## Build your own

For the frame in the photos, you’ll need these [parts and tools](https://chiamaslab.github.io/federfunk/#parts).

- A microphone and a computer running BirdNET-Go
- A Waveshare 13.3-inch color E Ink kit with its ESP32-S3 controller
- A compatible rechargeable battery, a USB-C data cable and 2.4 GHz Wi-Fi
- A picture frame and mat board

I used a **9 × 12 inch frame** and cut my own mat. That’s about as small
as I’d go. Choose a larger frame if you prefer a wider border.

1. **[Start the server](https://chiamaslab.github.io/federfunk/#server).**
   Run FederFunk alongside BirdNET-Go and open the dashboard on your phone
   to check that you can see today’s birds.
2. **[Set up the display](https://chiamaslab.github.io/federfunk/#display).**
   Program the board over USB and check that the picture appears on the screen
   before you mount it.
3. **[Fit the frame](https://chiamaslab.github.io/federfunk/#frame).**
   Try a paper template first. Check that the title and QR code are visible,
   then cut the mat and mount the board and battery on the back.

## Make it yours

Scan the frame’s QR code on your home Wi-Fi to open the dashboard.
Turn on **[Bird names](https://chiamaslab.github.io/federfunk/#names)**,
preview the labels and select **Apply changes**. The frame picks up the
new picture at its next scheduled update.

<p align="center">
  <a href="https://chiamaslab.github.io/federfunk/#names"><img src="docs/build/names.png" width="520" alt="Dashboard preview with names below a chickadee, a waxwing and a finch"></a>
</p>

You can also [check battery life](https://chiamaslab.github.io/federfunk/#battery),
change the update schedule or pause updates overnight.

You can [try the dashboard](naturalist/README.md#try-it) on your computer
with sample data before buying a microphone or display.

---

<!-- Keep links from earlier printed guides near the firmware reference. -->
<a name="quick-start"></a><a name="quick-start-without-an-agent"></a><a name="select-the-display"></a><a name="large-display-wiring"></a><a name="troubleshooting"></a>
[Firmware reference](docs/firmware.md) · [Dashboard guide](naturalist/README.md) · [Markdown build guide](docs/build-instructions.md)

Based on [Thomas Schmid’s FederFunk](https://github.com/tschmid/federfunk).
