# Scripts and open windows on the MPC

For a long time our scripts did nothing while a window was open on the MPC, because "native calls can abort the MPC while a popup is open".
We took that over from other projects and never saw it ourselves. In January 2027 we looked where it comes from.

## What is known

- **One crash, 2026-11-18**, in [mpc-launchpad-pro-mk3](https://github.com/fuzboxz/mpc-launchpad-pro-mk3): the quantize button was pressed while no project was
  loaded. The MPC ended, `pcall` does not catch that. (Commit `648a41b`.)
- The next commit, `d6cc89c`, notes that the window `New Project` was open at that moment, as it is after every start, and locks the script for **every** window.
- From there the rule went into [the list of findings of Open MPC](https://github.com/open-mpc/mpc-controllers/blob/main/docs/findings/COMMUNITY.md) (C6) and into our
  limitation L8. What was seen on a device after that is only that the lock works.

So the window and the missing project were there at the same time. We found no report of a crash over a window with a project loaded.

## It is the missing project

MPC 3.11 in an emulator, 2027-01-02. The same call, `mpc.controlSurface.quantizeApply`:

| | Result |
| --- | --- |
| No project yet, `New Project` open | the call comes back, a second later the MPC ends with `SEGV` and starts again. Seen in both of two runs |
| Project loaded, `New Project` open | no crash |
| Project loaded, over MPC Question, Mode Select, Track Settings, Tempo, Preferences, and without a window | no crash |

Volume, pan, sends, mute and solo, with a project that has a drum track:

| Test | Result |
| --- | --- |
| 256 changes over each of Mode Select, Insert Effects List, Track Settings, Clip Settings, Sequence Settings, Tempo, Preferences, Pad Perform | no crash, every change was taken |
| About 100 changes over each of MPC Question, Locate, Sequence Edit, Undo History, Plugin Select, Track Select, and 150 over New Project | no crash |
| About 90 changes while another project takes the place of this one | no crash, one run |
| Q-Links in the mode Screen turned with `Touch` and `Twist`, 108 to 129 times over each of 13 windows, then while windows open and close quickly | no crash, no error |
| 27 other calls over each of 14 windows: make, name, launch, copy and delete clips, rows, tempo, metronome, record arm, automation, monitor, inserts, rename and make a track, open another window, and at last delete the selected track | no crash, no call refused, the track was gone each time |
| `LoadTrack` into a new track over these windows, and the track deleted while the MPC still loads it | no crash |
| The real `WebMixer.lua`, with changes as from the page, over Mode Select, Insert Effects List, Track, Clip and Sequence Settings, Tempo, Preferences, Locate | no crash, the page shows the right values |
| Fader, pan, send and mute moved quickly, then looked at after 0.5 s, 2 s and after the window was closed | the values stay |

Once, in the last test, the last change of a send and of mute got lost. No window was open then, and it did not come again. The cause is not known.

An emulator is not an MPC. The window for saving does not open there by its name; it was tried on an MPC Live III with 3.11, no crash. Not tried: Q-Links in the other modes, and setting routes and clips through the Live Library over one.

## Rules for scripts

- Without a project, do nothing. That is the case of the crash. The mixer stays away under `New Project` and `Progress` (`CFG.busy` in `WebMixer.lua`).
- With a project, a window is no reason to wait. Look first whether the track is there and still has the name you know.
- Wait only for a window that your own call opens: the MPC can ask for a name when a track is loaded. `lib/newtrack.lua` remembers which window was there before.
- `LoadTrack` needs a file that is written completely. Right after `SaveTrack` it fails.
- Write down for a rule like this whether it was seen or taken over, and from where.
