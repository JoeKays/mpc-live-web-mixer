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
> can open it, until you [open it for your network](https://github.com/JoeKays/mpc-live-web-server#who-can-open-the-pages).

> **It uses undocumented parts of the MPC software**, through the Live Library. It is made for MPC OS 3.10 and 3.11 and tested on an MPC Live III with
> 3.11.0.12. With another MPC OS parts of it will probably not work until there is an update. Save your project first.

> **Do not install it next to mpc-oxi-e16 v1.9.3 or older.** Those bring a web server of their own on the same port. Update to [v2.0.0](https://github.com/JoeKays/mpc-oxi-e16/releases/latest) with its `OXIE16Setup` first, that one works with it.

## Install

You need an MPC with 64-bit software (Gen2) and root access over SSH. Install these, in this order:

1. [Live Library](https://github.com/JoeKays/mpc-live-library)
2. [Live Web Server](https://github.com/JoeKays/mpc-live-web-server) 0.1.1 or newer. Its installer asks whether your network may open the pages
3. Live Web Mixer: unpack the zip of a [release](https://github.com/JoeKays/mpc-live-web-mixer/releases) on the MPC and run `sh install.sh` in its folder
4. On the MPC switch on `Preferences > Enhancements > Unverified Controller Scripts` and restart it. The script of the mixer has no checksum of Akai

The page works better with these, but does not need them:

- [Live Track Recorder](https://github.com/JoeKays/mpc-live-track-recorder): `Tracks` records one file per channel
- [Live Output Recorder](https://github.com/JoeKays/mpc-live-output-recorder): `Outputs` records the outputs, and their meters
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
```

`WebMixer.lua` holds copies of four closures, between `BEGIN` and `END`. They come from the Live Library, the Live Web Server and
[mpc-oxi-e16](https://github.com/JoeKays/mpc-oxi-e16).
