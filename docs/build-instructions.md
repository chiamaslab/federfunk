# Build a “Heard Today” bird frame

[Read the illustrated HTML guide](https://chiamaslab.github.io/federfunk/) · [Download the printable PDF](https://chiamaslab.github.io/federfunk/Heard-Today-Build-Guide.pdf)

A house finch sings outside. A microphone picks up the call, BirdNET-Go identifies it, and a drawing of the finch joins today's picture. If the finch keeps singing, its drawing can grow larger. One bird can account for many detections.

<p align="center">
  <a href="build/shelf.jpg"><img src="build/shelf.jpg" width="375" alt="The finished frame on a shelf by the window, showing three birds under the title Heard Today"></a>
</p>

**Already have a working frame?** Jump to [adding bird names](#add-bird-names) or [checking battery life](#check-battery-life).

## How a call becomes a picture

![A microphone feeds BirdNET-Go. The FederFunk server on the same Pi or container uses its detections to draw the picture. The battery-powered ESP32-S3 checks in over Wi-Fi and drives the E Ink screen.](build/how-it-works.svg)

**On the always-on computer**, two programs work together. [BirdNET-Go](https://github.com/tphakala/birdnet-go) listens and identifies calls. The FederFunk **Naturalist server** reads the day's species and counts, matches them to illustrations, and arranges the picture. It also serves the dashboard you open on your phone. You can run both programs on one Raspberry Pi or in the same Linux container.

**On the back of the frame**, a small Wi-Fi board called the ESP32-S3 wakes up, reports its battery level and asks for the latest picture. It updates the screen when needed and goes back to sleep. E Ink keeps the picture visible between updates. The audio stays at the listening station.

## What to gather

- **Listening station** — A microphone feeding a working BirdNET-Go installation. If you're starting from scratch, [set up BirdNET-Go](https://github.com/tphakala/birdnet-go#readme) and confirm you can see detections there first.
- **Display** — The [Waveshare ESP32-S3-ePaper-13.3E6](https://docs.waveshare.com/ESP32-S3-ePaper-13.3E6) kit with its six-color panel, controller board and ribbon cable. This guide uses the 13.3-inch version.
- **Power** — A [protected rechargeable lithium battery](https://learn.adafruit.com/li-ion-and-lipoly-batteries/protection-circuitry) compatible with the board's charger and two-pin MX1.25 **BAT** socket. Verify the plug's polarity against the [board schematic](https://files.waveshare.com/wiki/ESP32-S3-ePaper-13.3E6/ESP32-S3-ePaper-Driver-Board.pdf) before connecting it. The adjacent **SPK** socket is for a speaker.
- **Frame** — Choose a frame that holds a 9 × 12 inch print or larger. [Here’s the one I used](https://www.amazon.com/dp/B0DHGC2LWX). You'll also need mat board, paper for a test opening, a ruler, a mat cutter and a way to secure the board and battery to the backing.
- **Setup** — A 2.4 GHz Wi-Fi network, a USB-C **data** cable, and a computer with Git and Python 3.10 or newer. The commands below use a macOS or Linux terminal. [Windows command substitutions](../README.md#quick-start) are in the firmware guide.

## 1. Get the picture working in a browser

On the computer running BirdNET-Go, open a terminal. If you already have the project, start in its `naturalist` folder and skip the first two lines.

```sh
git clone https://github.com/chiamaslab/federfunk.git
cd federfunk/naturalist
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Find the computer's local network address in your router or network settings. Replace `FRAME_HOST` below with that address and `America/Denver` with your local time zone. Start the server and leave the terminal open.

```sh
.venv/bin/python server.py --birdnet http://127.0.0.1:8080 \
  --bind 0.0.0.0 --timezone America/Denver \
  --dashboard-url http://FRAME_HOST:8001/
```

Here `127.0.0.1` means the computer or container running the command. If BirdNET-Go runs in a different container, use its reachable address after `--birdnet`. Make port 8001 reachable from your home network only. The dashboard has no login.

| What you want | Address |
| --- | --- |
| Open the dashboard on your phone | `http://FRAME_HOST:8001/` |
| Give the ESP32 its picture in step 2 | `http://FRAME_HOST:8001/api/v1/display/current_large.bin` |

**Check it on your phone over Wi-Fi.** You should see today's picture or “Listening for visitors” on a quiet day. Under **Schedule**, set **Sun location & time zone** for your station. For an evening test, turn off **Pause overnight**. Select **Apply changes** to save your settings. You can restore the pause after the test.

For a permanent installation, keep the server running across restarts. The [Naturalist setup notes](../naturalist/README.md#try-it) cover the Debian service installer and a sample mode you can try without a microphone.

## 2. Load the program onto the ESP32

Test the display before fitting the mat. With USB and battery disconnected, seat the ribbon squarely, check the contacts and close the latch. Keep the factory switch positions on this board. See [large display wiring](../README.md#large-display-wiring) if the panel is already assembled.

Connect the verified battery and the USB data cable. For a USB-only test with no battery attached, set `batteryInstalled` to `false` in [BatteryConfig.h](../src/BatteryConfig.h) before building. Set it back to `true` and upload again when you fit the battery.

On the computer connected by USB, open a **second terminal** in the `federfunk` folder. If this is a different computer, clone the project there first. Run the setup script to install the programming tools.

```sh
python3 scripts/bootstrap.py
.venv/bin/pio device list
```

Open `src/BirdDisplayConfig.h` in a text editor. Fill in `wifiSsid` and `wifiPassword` with your network name and password. Set **`largeImageUrl`** to the full `.bin` address from step 1, with the same host address you tested on your phone. Keep this file and the compiled firmware private.

Replace `YOUR_PORT` in the commands below with the ESP32's USB JTAG/serial port from the list. Check the board before uploading.

```sh
.venv/bin/python -m esptool --chip esp32s3 --port YOUR_PORT flash_id
```

The photographed board is an **ESP32-S3-WROOM-2-N32R16V** with **32 MB flash and 16 MB PSRAM**. If yours differs, [check the profile](../README.md#select-the-display) before proceeding. The default build targets a smaller screen, so include `-e esp32-s3-13in3e6`.

```sh
.venv/bin/pio run -e esp32-s3-13in3e6 -t upload --upload-port YOUR_PORT
.venv/bin/pio device monitor --port YOUR_PORT --baud 115200 --dtr 0 --rts 0
```

**Check the screen.** During the active schedule, the serial monitor should show a 960,000-byte download, `E-paper refresh complete.` and a sleep message. The full refresh takes about 25 seconds. The picture stays visible when the USB port disappears during sleep.

## 3. Cut the mat and fit the frame

I used a 9 × 12 inch frame and cut my own mat. That’s about as small as I’d go. Choose a larger frame if you’d like a wider border.

Check the space inside the frame before buying. The [full panel](https://files.waveshare.com/wiki/13.3inch%20e-Paper%20HAT%2B/13.3inch_e-Paper_%28E%29_user_manual.pdf#page=6) measures **208.8 × 284.7 mm** (8.22 × 11.21 inches) in portrait. Leave room for the ribbon cable.

| Front | Back |
| --- | --- |
| [![Frame and hand-cut mat with the title and lower-right QR code visible](build/front.jpg)](build/front.jpg) | [![The ribbon passes through a slot in the backing to the blue ESP32 board. The battery sits beside the folding stand.](build/back.jpg)](build/back.jpg) |
| Check the title, illustration edges and white space around the QR code. | The ribbon passes through the backing. The USB-C port faces the open side of the board. |

1. **Find the visible picture.** Choose **Portrait** under **Orientation**. If the image is upside down, turn on **Rotate display 180°**. Select **Apply changes** and wait for the next update. On older versions without the switch, turn the loose panel to put the title at the top.
2. **Try a paper mat first.** Trace the frame backing for the outer size. Center the window on the visible picture. The glass has unequal borders. The [active display](https://files.waveshare.com/wiki/13.3inch%20e-Paper%20HAT%2B/13.3inch_e-Paper_%28E%29_user_manual.pdf) is about **202.8 × 270.4 mm** in portrait. Measure your own opening with the paper in place before cutting mat board.
3. **Check the corners.** Scan the QR code through the test opening if you use it. Leave the white border around the code visible. The server's [artwork margins](../naturalist/README.md#frame-mat-and-image-margins) describe where ink can appear. Use the paper template for the actual cut.
4. **Fit the electronics.** Disconnect USB and the battery. Remove the panel before cutting a smooth slot in the backing for the ribbon. Support the panel evenly behind the mat. Route the ribbon through the slot without a sharp fold. Mount the board with clearance underneath, reconnect the ribbon, and secure the battery clear of the stand and retaining clips.
5. **Test in place.** Reconnect the battery, leave USB-C accessible for charging and set the frame on its shelf. After the next check-in, confirm that the dashboard shows a new battery reading.

## Add bird names

Open the dashboard or scan the frame's QR code. Under **Make it yours**, switch on **Bird names**. The three thumbnails preview the change. Scroll down and select **Apply changes**. The frame picks up the new picture at its next scheduled wake. If updates are paused overnight, the change waits until morning.

![FederFunk sample dashboard with Bird names switched on and labels under a Black-capped Chickadee, Cedar Waxwing and House Finch](build/names.png)

*This [sample collage](../naturalist/artwork/README.md#sources-and-attribution) shows the three most frequently heard species. Use the same switches to add scientific names or detection counts. No USB cable is needed for these changes.*

## Check battery life

Open **Battery → Battery history**. The two screenshots below use the same recorded check-in on **December 30, 2026**. Each dot is a reading sent by the frame when it woke up. The gaps between groups of dots in the weekly view are overnight pauses.

| Last 30 days | Last 7 days |
| --- | --- |
| ![393 readings from November 30 to December 30, with a mid-month recharge and a final reading of 53 percent](build/battery-30.png) | ![91 readings from December 23 to December 30, ending at 53 percent and 3.78 volts](build/battery-7.png) |
| The jump in the middle shows a recharge. | The estimate fell from 81% to 53% over the week. |

At **53% (3.78 V)**, the dashboard estimated **6–13 more days to the 5% warning**. Older dashboards forecast to 15%. The range reflects the recent voltage trend. Actual time between charges varies. The dashboard waits for at least eight consistent readings spanning six hours with enough decline to calculate a range. Charging or a long gap can make the estimate disappear.

**Schedule → Check every** sets the time between daytime checks. The default is 30 minutes. This frame used 60 minutes and paused overnight. A longer interval means fewer checks and a longer wait for new birds. Select **Apply changes** to save your interval. [More about the battery warning and low-voltage pause](../naturalist/README.md#update-interval-and-power-savings).

## If something looks wrong

| What you see | What to check first |
| --- | --- |
| Dashboard opens, but the frame stays blank | Check the active schedule, Wi-Fi and `largeImageUrl`. The ESP32 needs the full HTTP picture address, including `.bin`. |
| A bird appears in the counts but is missing from the collage | Open **Illustration library**. The collage needs matching artwork for that species. [Add drawings](../naturalist/README.md#download-the-reviewed-illustration-library) if needed. |
| No USB port when you want to upload | Hold **BOOT**, tap **RESET**, then release **BOOT**. List the ports again. |
| The picture stays the same | Check the latest battery timestamp and schedule. The board can check in and skip a refresh if the picture hasn't changed. |

See [firmware troubleshooting](../README.md#troubleshooting) for cable, memory and display errors.
