# Live Web Mixer

All channels and clips of the MPC in a browser, for tablets, phones and computers: faders, pan, sends, mute, solo, meters, inserts, inputs and
outputs, MIDI routing, and the clip matrix with its rows and settings.

```
http://<address of the MPC>:8616/webmixer/          the mixer
http://<address of the MPC>:8616/webmixer/#clips    the clips
http://<address of the MPC>:8616/webmixer/#both     both
```

![Clips and mixer in the browser](docs/images/mixer.png)

What everything does: [the mixer](docs/MIXER.md), [the clips](docs/CLIPS.md).

> **There is no password.** Who can open the page can move the faders and delete tracks and clips. After the installation only the MPC itself
> can open it, until you allow it on the MPC or [open it for your network](https://github.com/JoeKays/mpc-live-web-server#who-can-open-the-pages).

> **It uses undocumented parts of the MPC software**, through the Live Library. It is made for MPC OS 3.10 and 3.11 and tested on an MPC Live III with
> 3.11.0.12. With another MPC OS parts of it will probably not work until there is an update. Save your project first.

> **Do not install it next to mpc-oxi-e16 v1.9.3 or older.** Those bring a web server of their own on the same port. Update to the [latest version](https://github.com/JoeKays/mpc-oxi-e16/releases/latest) with its `OXIE16Setup` first, that one works with it.
> Your templates of `+ Track` from back then are in `MPC Documents/Devices/OXIE16/`: copy the files `track-template.*` and the folder `track-template_[TrackData]` to `WebMixer/` next to it.

## Works together with

This is one of seven projects for the MPC. Take only what you need, they find each other. All are in the [Open MPC catalog](https://open-mpc.github.io/).

| Project | What it does | Needs |
| --- | --- | --- |
| [Live Track Recorder](https://github.com/JoeKays/mpc-live-track-recorder) | an insert that records tracks live, one file each | - |
| [Live Output Recorder](https://github.com/JoeKays/mpc-live-output-recorder) | records the outputs live, and gives mixer and E16 their meters | - |
| **Live Web Mixer** (this one) | mixer and clips of the MPC in a browser | Live Library, Live Web Server |
| [OXI E16 for MPC](https://github.com/JoeKays/mpc-oxi-e16) | the OXI E16 as a controller for mixer and Q-Links | Live Library |
| [Live Web E16](https://github.com/JoeKays/mpc-live-web-e16) | the layout editor for the OXI E16, in a browser | Live Web Server |
| [Live Library](https://github.com/JoeKays/mpc-live-library) | what the script API of the MPC does not offer, for scripts | - |
| [Live Web Server](https://github.com/JoeKays/mpc-live-web-server) | one web server for the pages of all of them | - |

## Install

You need an MPC with 64-bit software (Gen2) and root access over SSH.

### With the Plugin Manager

> **The Plugin Manager on the MPC does not install what this one needs.** Install **Live Library** and **Live Web Server** there yourself.

1. Install Live Library, Live Web Server and Live Web Mixer
2. On the MPC switch on `Preferences > Enhancements > Unverified Controller Scripts` and restart it. The script of the mixer has no checksum of Akai
3. The MPC asks on its screen whether your network may open the pages. Press `OK`, and once more in the second window. Then it shows the address.
   There is no password: everybody in the network can use them then. The button `MENU` means no
4. Open the address in a browser, or `http://<address of the MPC>:8616/webmixer/`

No question? [How to open the pages later](https://github.com/JoeKays/mpc-live-web-server#who-can-open-the-pages).

### By hand

Install these, in this order:

1. [Live Library](https://github.com/JoeKays/mpc-live-library)
2. [Live Web Server](https://github.com/JoeKays/mpc-live-web-server) 0.2.0 or newer. Its installer asks whether your network may open the pages, otherwise the MPC does later
3. Live Web Mixer: unpack the zip of a [release](https://github.com/JoeKays/mpc-live-web-mixer/releases) on the MPC and run `sh install.sh` in its folder
4. `Unverified Controller Scripts` as above

### Goes well with it

The page works better with these, but does not need them:

- [Live Track Recorder](https://github.com/JoeKays/mpc-live-track-recorder): `Tracks` records one file per channel
- [Live Output Recorder](https://github.com/JoeKays/mpc-live-output-recorder): `Outputs` records the outputs, and their meters.
  On the Live III it needs the patch *restore addins after a reboot* of OpenMPC, the mixer itself does not
- [OXI E16](https://github.com/JoeKays/mpc-oxi-e16): works side by side with the mixer

`sh /data/mpc-addins/webmixer/uninstall.sh` removes it. The templates of `+ Track` are yours, they stay in `MPC Documents/Devices/WebMixer/`.

## How it works

`WebMixer.lua` is a controller script without a port, so the MPC loads it at every start. It makes the picture for the page in `web/` and does what is
tapped there. The MPC reads scripts only from its own `Devices` folder: `live-web-mixer.so`, the part the MPC preloads, copies the script there and does
nothing else. On the Live III add-ins are not loaded after a reboot, unless the patch *restore addins after a reboot* of OpenMPC is installed. The
mixer works without it, because the script is in its place then and starts the server.

## Build and test

```
sh build.sh arm64             # live-web-mixer.so, with docker
bash test_starter.sh          # Linux with gcc
lua5.4 tests/test_mixer.lua   # the script against a stand-in for the MPC
node tests/test_link.js       # the connection of the page
```

`WebMixer.lua` holds copies of four closures, between `BEGIN` and `END`: two from `lib/`, one of the Live Library and one of the Live Web Server.
`python tools/embed-libs.py` brings them up to date. What page and script say to each other: [docs/PROTOCOL.md](docs/PROTOCOL.md).

## Not from Akai

No software or firmware of Akai Professional or inMusic is in this repository. This project is not connected with Akai Professional or inMusic and not
endorsed by them. Akai Professional and MPC are trademarks of inMusic Brands, Inc.
