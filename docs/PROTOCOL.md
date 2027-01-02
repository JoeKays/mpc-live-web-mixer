# The protocol between page and script

`WebMixer.lua` is a controller script for the page in `web/`. Its `.ini` names no port, so the MPC loads it at every start. It
sends the page a picture as JSON through `/webmixer/api/events` of the [Live Web Server](https://github.com/JoeKays/mpc-live-web-server): `v` is 1, `n` a counter of seconds, so that an idle picture still shows a sign of
life, `rec` 1 = the outputs, 2 = the tracks are recorded, and `mix`. The way back are lines to `/webmixer/api/do`. The page sends
`=m<what>.<channel> <value>`, and `=m1 <channel> <value>`; the server keeps only the newest of each.

**Next to `OXIE16.lua`** of [OXI E16 for MPC](https://github.com/JoeKays/mpc-oxi-e16). Both scripts run in the MPC and do not talk to each other, except for one thing: reading the Live Track Recorder inserts
takes their peaks away, so only one script may do that. `OXIE16.lua` writes a number to `/dev/shm/oxie16-script` every second. While it
changes, the mixer calls `oxie16_meter_read` with 1 as the first argument (only look), and leaves it to `OXIE16.lua` to find the tracks of the
inserts and to start the recorder when `Record Tracks` is pressed in one. After six seconds of silence it does all that itself. Without both scripts the insert starts the
recorder itself, 8 seconds after the last call with 0. Both ask the
recorders for their state, so a recording that was started on one side shows on the other.

| What | Meaning |
| --- | --- |
| 1 | "somebody looks", every second; channel = position of the first one on the screen, value = how many. 3 s without it end the mixer data |
| 2, 3, 4-7 | volume, pan, sends 1-4, 0-16383 |
| 8, 9, 10 | mute, solo, record arm, 0 or 1 |
| 11 | select this track on the MPC |
| 12 | automation: 0 off, 1 read, 2 write |
| 13 | monitor: 0 off, 1 in, 2 auto, 3 merge. On an audio track the audio monitor, else the one for MIDI |
| 15, 16 | MIDI input channel (0 = all, 1-16), MIDI output channel (0-15, 16 = off) |
| 17, 18, 19 | a MIDI port: bits 0-13, bits 14-27, then bits 28-31 plus 16 for the output port; 19 sets it |
| 21 | delete this track. The value is a sum of the name on the screen (`n = (n * 31 + byte) % 16381`), nothing happens if it does not fit |
| 25 | audio output: 1-8 submix (tracks only), 9-24 output pair, 101-132 one output (101 = Out 1). In the picture `out` = 1 says that it works, `mono` is the number of pairs that have single outputs, 0 = unknown |
| 26 | audio input of an audio track: 0-13 stereo pairs, 16-43 single channels, hardware first, then USB. `in` in the picture: hardware and USB input channels, 0 = unknown |
| 27 | Send To: 0 none, else the track + 1 |
| 35 | insert effect: value = slot (0 = first) * 2 + 1 for on, + 0 for off |
| 36 | selects the track and opens a window on the MPC: 0 list of insert effects, 1 track settings, 2-9 the effect in slot 1-8 |
| 41 | the input of this audio track forgets its highest level, see `ic` |
| 22-24 | rename a track: 22 one byte of the new name (channel = its place, 0-39), then 24 the end (channel = length, value = sum), then 23 with the track and the sum of its old name |
| 20 | Live Track Recorder on this channel, 0 or 1: the switch "Arm Track" of its Live Track Recorder insert. Not while it records |
| 14 | transport (channel: 0 for stop and play, else the number of the button, so that no tap replaces another one): 0 stop, 1 play, 2 play start, 3 record on/off, 4 overdub on/off, 5 Live Track Recorder start/stop, 6 the same for the Live Output Recorder, 14/15 stop/start the Live Track Recorder, 16/17 the same for the Live Output Recorder (these the page uses), 7 save the selected track as template, 8-13 new track from the template: Drum, Keygroup, Plugin, MIDI, CV, Audio (`track-template.xtd`, `xty`, `xtp`, `xtm`, `xtc`, `xta` next to `WebMixer.lua`; `api/dir/templates` lists what is there). Works with a window open too |

Channels: 0-127 tracks, 128-135 submixes, 136-139 returns, 140-155 outputs. The picture then has a field `mix`:

| Field | Meaning |
| --- | --- |
| `pop` | there is no project, or another one is loaded: nothing is read or changed ([why](WINDOWS.md)) |
| `play`, `rec`, `dub` | the sequencer runs; record is on; overdub is on |
| `done`, `sel` | all channels were looked for once; the selected track, -1 = not known |
| `ch` | per channel `[id, name, color, type, volume, pan, send 1, 2, 3, 4, flags, automation]`, -1 = does not exist. Tracks have one more: `[monitor, input port, input channel, output port, output channel, Send To]`, `null` = not known; on audio tracks only the monitor. Send To: 0 none, the track + 1, -1 = not clear. Input channel: 0 = all, 1-16. Output channel: 0-15, 16 = off. Ports: `0x7FFFFFFE` global, `FD` all, `FC` none, `FA` pads, `F9` keyboard, `F6` DIN, `FB` DAW, `F5` as input Pitch to MIDI, `F5` and `F4` as output none; any other number is a hash of the name of a connected device; `/api/ports` lists them as `{"in":{"<number>":"<name>"},"out":{...}}`. Flags: 1 mute, 2 solo, 4 arm; 8, 16, 32 = the channel has that switch |
| `u` | the meters in the order of `ch`, left and right, two hex digits each, 0-127 for -60 to 0 dBFS after fader and pan. `--` = none; only the right one `--` = one bar for both |
| `cl` | overload in the order of `ch`: `1` for half a second after a level of 0 dBFS or more, else `0` |
| `nt` | the notes in the order of `ch`, two hex digits each: velocity 0-127, falling. `--` = not known |
| `iu` | audio tracks: the level of their input in the order of `ch`, left and right, two hex digits each as in `u`, before monitor and inserts. `----` = no audio track, or a Live Library before 0.5.0 |
| `ic` | the input was too loud, in the order of `ch`: 1 left, 2 right, 3 both, 0 no. The MPC keeps the highest level, this is whether it was -0.3 dBFS or more, until 41 or another input |
| `st` | one character per channel in the order of `ch`: `1` armed for the Live Track Recorder, `0` not, `-` no insert with that switch |
| `fx`, `ins` | insert effects. `fx`: names, `ins`: in the order of `ch` one list per channel, a number per slot: 0 empty, else the place in `fx` from 1, negative = off; 0 instead of a list = not known. An empty name: an effect of an unknown class |
| `stems` | the Live Track Recorder: seconds, channels, last error (`S.stem.errs`), count of errors. Whether it runs says `rec` of the picture |
| `master` | the same for the recorder of the outputs, without channels (`S.rec.errs`) |
| `say` | a count and a text for the user, new when the count changes |

Reading is spread out: per tick at most a few channels, those on the screen first.

## Clips

The clip pages (`web/clips.js`) use the same lines. Column = track 0-127, row 0 = the arrangement.

| What | Meaning |
| --- | --- |
| 28 | "somebody looks at the clips", every second, with 1; channel = first row on the screen, value = how many. The columns are those of 1 |
| 29 | one slot: channel = column, value = row + 256 * action. 0 launch (row 0: the arrangement of the track), 1 select, 2 create, 3 delete, 4 paste, 5 rename, 6 stop the track, 7 select it and open `Clip Settings` on the MPC |
| 30 | one row: channel = row, value = action + 16 * number. 0 launch, 1 insert (number 1 or 8), 3 insert and capture, 4 clear and 5 delete (number = the count of rows on the screen, else nothing happens), 6 paste (number = the row to copy), 7 stop all |
| 31 | a setting: channel = its place in `set`, value; 7 metronome, 8 count-in, 9 launch quantization (as in `q`) |
| 32 | tempo in 1/50 BPM |
| 33 | the sum of the name of the clip on the screen, right before 29 with delete or rename. The new name comes with 22 and 24 |
| 34 | the clip to copy: channel = column, value = row; right before 29 with paste. Never over another clip |
| 37 | "the panel shows this slot", every second: channel = column (155 = the row alone), value = row (0 = the arrangement). `one` stops 3 seconds after the last one |
| 38, 39, 40 | one value of the panel, 24 bits in three lines, channel = which one (below). 38: the upper 10 bits + 1024 * check, 39: the lower 14 bits `n`, 40: does it, value = column * 128 + row. check = the lowest 4 bits of `n ^ n>>4 ^ n>>8 ^ n>>12`; if it is wrong, or a part is missing, nothing happens |

What 40 sets. Positions are pulses, 960 for a quarter:

| Channel | Of | Value |
| --- | --- | --- |
| 0 to 4 | clip | launch mode (0 trigger, 1 toggle), quantization (0 global, 1 off, 2 8 bars, 3 4 bars, 4 2 bars, 5 1 bar, 6 1/2 to 11 1/64), color, legato, loop |
| 7 to 11 | clip | start, end, loop start, loop end, color as the track |
| 26 to 30 | clip | flatten, flatten Elastique, edit clip, open Copy Clip To Arrangement, open Grid View |
| 5, 6, 12 to 15 | arrangement | loop start, loop end, loop, punch, punch in, punch out |
| 16, 17 | row | follow action (0 none, else the action + 1), its time |
| 19, 20 | row | this follow action for all rows, no row has one |
| 21, 22 | row | take a snapshot, clear it |
| 23 | row | tempo in 1/50 BPM, 0 = none |
| 24, 25 | row | color, the color of the row for its clips |

Follow actions: 0 stop, 1 back to the arrangement, 2 previous, 3 previous or last, 4 next, 5 next or first, 6 the one that played before, 7 random
with this one, 8 random without it, 9 + n row n.

`mix` then has a field `clip`:

| Field | Meaning |
| --- | --- |
| `rows` | rows of the matrix with the arrangement |
| `x`, `y`, `w`, `h` | the part that follows |
| `s` | the states, row by row, one hex digit each: 0 no slot, 1 empty, 2 stopped, 3 will play, 4 plays, 5 will stop, 6 will record, 7 records, 8 will stop recording, 9 will overdub, 10 overdubs, 11 will stop overdubbing |
| `r` | the same for whole rows; all 0 without the library |
| `p` | how far the clip of each column is, two hex digits: 0-250 of its length (of the loop, once it is in it), 255 = nothing plays, or the plugin is missing |
| `i` | the clips in this part: `[column, row, color, name]` |
| `sel`, `org` | the selected slot; column and row at the top left of the screen of the MPC |
| `bpm`, `met`, `cnt` | tempo, metronome, count-in |
| `q` | launch quantization: 1 off, 2 8 bars, 3 4 bars, 4 2 bars, 5 1 bar, 7 1/4, 8 1/8, 9 1/16; `null` = not known |
| `no` | why `set` is `null`: 1 no plugin or an old one, 2 the plugin does not know this version of the MPC software, 3 still looking; 0 = it is known |
| `set` | `[fixed length, bars, record launch, clip record to, record arm, a tap selects, arrangement in the matrix]`, `null` = the plugin does not know them. Record launch: 0 clip, 1 record or clip, 2 record then clip, 3 record to selection. Clip record to: 0 overdub, 1 play. Record arm: 0 single, 1 multi |
| `l` | rows in this part with something to show: `[row, color or -1, follow action + 1 or 0, snapshot]` |
| `one` | the slot of the panel, `null` = no page shows one: `c`, `r` and, as far as they are known, the three below |
| `one.clip` | `[start, end, loop start, loop end, loop, legato, launch mode, quantization, color (-1 = as the track), bits of what can be set (channel 0 to 6), beats of a bar, pulses of a beat, audio track]` |
| `one.row` | `[color or -1, follow action + 1 or 0, its time, tempo or 0, snapshot, name]` |
| `one.arr` | `[loop, loop start, loop end, punch (-1 = not known), punch in, punch out, beats of a bar, pulses of a beat]` |

The states come from the library (`states` in `live-library.lua` of the [Live Library](https://github.com/JoeKays/mpc-live-library)), all in one go. Without it the script asks
`mpc.clipMatrix` slot by slot; that knows playing, recording and stopped only. The clip matrix aperture of the device is not used: the MPC
shows that window on its screen, and it has 16 x 16 slots at most.
