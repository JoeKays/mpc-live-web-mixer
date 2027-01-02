# The Live Web Mixer

All channels of the MPC on a tablet, phone or computer: tracks, submixes, returns and outputs. Open

    http://<address of the MPC>:8616/webmixer/

in a browser in the same network, or press `Mixer` in the editor. The Live Web Mixer is a script and a page of its own, with mixer and clips. It needs no
E16. If you have one, both work side by side and show the same. `Editor` on top leads back to the editor.

The clips have a page of their own, alone or together with the mixer: [CLIPS.md](CLIPS.md)

Every channel shows everything at once: mute, solo, automation, record arm, monitor, MIDI routing, sends 1-4, pan, fader, meters and insert effects.

- **Faders and sends:** drag up or down, with several fingers at once. A touch alone changes nothing, the fader starts
  from where it is. With a mouse the wheel works too, and dragging with Shift is finer.
- **Pan:** drag sideways, a double tap centers.
- **Record, Overdub, Stop, Play, Play Start** are in the bar on top. Play is green while the MPC plays, Record and
  Overdub are red while they are on and blink until the MPC plays.
- **Tracks** and **Outputs** in the same bar start and stop the [Live Track Recorder](https://github.com/JoeKays/mpc-live-track-recorder) and the
  [Live Output Recorder](https://github.com/JoeKays/mpc-live-output-recorder) and show how long they run. Tracks writes one FLAC file per channel, Outputs one for Out 1/2 and for every other output pair that plays. They record live, whether the MPC plays or is stopped. **Shift + Rec to Arrange** on the MPC does the same as Outputs. The files are in
  `MPC Documents/Recordings`.
- **+ Track:** set up a track the way you like it, for example with its output on a submix and `Track Rec` on insert 4,
  select it and choose `Save the selected track as template`. From then on the same menu makes new tracks from it, with
  output, inserts and sound, without clips. There is one template for each kind of track. Your other tracks stay as they are.
  An encoder of the E16 can do it too: choose `New track from template` for press or hold in the editor.
- **Output:** the list under the fader shows where the audio goes and changes it: `Sub 1`, `Out 1/2` and
  so on, after the pairs the single outputs like `Out 1`. `<none>` are those your MPC does not have.
  Right after a start it can take some seconds until the outputs are in the list.
  `-` and `+` step through it. It needs the [library](https://github.com/JoeKays/mpc-live-library), see [Install](../README.md#install). MPC scripts have no
  function for this, so the library uses the one behind the screen of the MPC. If a firmware is different, the line only
  shows the output, or nothing.
- **Insert effects** are next to the meter, slot 1 on top. As on the MPC, a tap selects the track and opens that
  effect on the MPC, a long press or right click switches it on or off. Blue is on, dashed and struck through is off, dark is empty.
  `FX` below them (or a tap on an empty slot) opens the list of all inserts of the track. On submixes and returns only the long press
  works. The names need the library.
- **Meters and notes:** the bars are the meters of the MPC itself, left and right, after the fader. A red mark on top
  means overload, 0 dB or more, as the red flash on the E16. The dashed line beside them goes up with every note
  the track plays or gets, as high as its velocity. Both need the library, but no insert on the track.
- **Input of audio tracks:** they have light grey bars there instead, left and right, or one for a single input: the level of the input chosen in `Audio in`, before monitor,
  inserts and fader. So they also move with the monitor off. If the input was too loud (-0.3 dB or more), the bar of that side gets a red end, however short it was. It stays until you tap it
  or choose another input, on all devices that show the mixer. What is distorted before it reaches the MPC cannot be seen here. Needs Live Library 0.5.0 or newer.
- **Rename or delete a track, or open its settings on the MPC:** right click on its head, on a tablet press it longer. You are
  asked again before it is deleted. `Track settings` and `Insert effects` select the track and open that window on the MPC. The
  same is in the tab `Track` of [the clip panel](CLIPS.md#the-clip-panel), the button with the split window on top opens it here too.
- **More channels:** swipe sideways, or use the buttons on top. The heads of the chosen group light up for a moment.
- **Tap the head of a track** to make it the active track on the MPC.
- **Follow:** the page scrolls to the track that is selected on the MPC.
- **Automation:** every tap goes one further: Off, Read, Write.
- **Live** (channels with the insert `Track Rec`): red text means this channel is recorded by it, which writes
  one FLAC file per channel. New inserts are on. The button is solid red and locked while it records. On the MPC it is the
  switch `Arm Track` on the page of the plugin, saved with the project. `Record Tracks` next to it starts and stops the recorder
  for all armed channels, no matter in which insert you press it.
- **Audio in** (audio tracks): the input the track records from, by list or with `-` and `+`: first the stereo pairs, then
  the single channels, `none` are those your MPC does not have. It works like the output, on the MPC Live III (and the
  XL, not tested).
- **Monitor:** on audio tracks it is the audio monitor, on all others the one for MIDI. Every tap goes one further:
  Off, In, Auto, Merge.
- **MIDI input:** the line below is `MIDI All` as long as nothing is set, else it shows the port, the channel and where the track
  sends to. Tap it to change them, from everything that is connected. MIDI tracks also have their output, next to the sends.
- **Send To** (in the same window, not on audio tracks): the track that also gets the MIDI of this one. Tracks that would send back to it are not
  in the list. It needs the library, like the audio output.

## What belongs to it

See [Install](../README.md#install). The templates of `+ Track` are in `MPC Documents/Devices/WebMixer/`, their samples in the folder
`track-template_[TrackData]` there.

## Good to know

- The insert `Track Rec` is only needed on channels you want to record with **Tracks**, on insert slot 4. If a firmware is different and the
  meters of the MPC cannot be read, a channel with the insert still has its meter from there.
- Two channels of the same name have no meter, rename one of them.
- The meters of the outputs need the Live Output Recorder. On the Live III it is loaded after switching on only with the patch *restore addins
  after a reboot* of OpenMPC. Without the patch `Outputs` says that it hears no sound. Everything else here works without it.
- While a project is made or loaded on the MPC, everything here waits. Other windows on the MPC stop nothing. [Why](WINDOWS.md).
- Changes made on the MPC show up right away for the channels on the screen, a moment later for the others.
- Messages show at the top, over the page, so nothing on it moves.
- Insert effects can be switched on and off here, not loaded or removed. The outputs show none.
- Changes of audio inputs, outputs, audio monitors and Send To cannot be taken back with Undo on the MPC.
- Something does not work? `Log` in the tab `Settings` of [the clip panel](CLIPS.md#the-clip-panel), or `http://<address of the MPC>:8616/webmixer/log.html`, shows the versions and messages.
- There is no password. Everybody in the same network can move the faders and delete tracks. [How to lock it](https://github.com/JoeKays/mpc-live-web-server#who-can-open-the-pages).
