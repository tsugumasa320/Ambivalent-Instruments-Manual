# Changelog - Ambivalent Instruments

## [2.0.9] - 2026-12-25

### New Modules

- **[Loop](loop/index.md)**: Stereo tape looper. Press the red key to record, press again to loop, hold to erase. Overdub, freeze, undo, forward / reverse speed, and loops saved with the patch.
- **[Hive](hive/index.md)**: Slowly shifting spectral filter with a built-in drone. Plug in your own audio to filter it instead.
- **[Glitch Osc](glitch-osc/index.md)**: Stereo polyphonic oscillator made of two loops that bend each other's pitch.
- **[Forbidden Boids](forbidden-boids/index.md)**: Noise source and spectral filter where a flock of birds decides which pitches you hear.
- **[Refractor](refractor/index.md)**: Reverb whose sound changes each time it goes around, with six modes, freeze, and eight presets.
- **[Codec Decay](codec-decay/index.md)**: Breaks sound the way low-bitrate audio does, with dropouts, a decaying tail, and freeze.
- **[Vowel Space](vowel-space/index.md)**: Filter that makes any sound speak. Drag a point across a map of mouths to change the vowel, with man, woman, and child voices.
- **[Spatial 360](spatial360/index.md)**: Headphone panner. Drag a sound anywhere around your head and set it spinning.
- **[Shuttr](shuttr/index.md)**: Stereo noise gate and ducker with a level display, sidechain input, lookahead, and a button that opens it while pressed.
- **[Lowsn](lowsn/index.md)**: Extreme stereo saturator with drive CV and level compensation.

### Existing Patches May Sound Different

- **EQ8 / Feedback EQ8**: Bands now boost and cut by the dB shown. Before, the real change was about twice as large. To get the old sound back, double the slider values (settings beyond ±6 dB can no longer be matched).
- **Feedback EQ8**: The feedback amount now matches the displayed percentage, so self-oscillation starts at different settings.
- **Delay**: **Reverse** follows **time**, **Ping-Pong** plays the synced note length, and **Octave** returns every note and chord exactly one octave up. Moving **time** no longer adds noise to the highs in Repitch and Ping-Pong. The original sound is no longer dulled at any **wet** setting.
- **Grainer**: **quant** steps are in tune, **position** no longer wraps around at its ends, and freeze holds what you just played without clicks. With **quant** at 0, in-between pitches stay in tune at every sample rate. The random pattern of grains is different every time Rack starts.
- **AutoPanTremolo / Seq8**: Both stay locked to the clock when it stops, restarts, or swings. A sudden tempo jump is followed one beat later.
- **AutoPanTremolo**: No clicks when **phase** jumps or Invert is switched. The random steps are different every time Rack starts.
- **NØ!SE//ERR**: Patches saved in 2.0.7 or earlier open with their original pitch and gain. Patches already re-saved in 2.0.8 cannot be recovered.
- **NØ!SE//ERR**: Fast **cutoff** CV no longer breaks the filter into noise. The faster the CV and the higher **Q**, the quieter the result: up to about 3 dB at 5 Hz, and more than 20 dB at 1 kHz and above. **Q** CV no longer makes loud pops, and gets quieter the faster it moves (up to about 8 dB, or about 15 dB with a very low **cutoff**). Nothing changes while both rest or move very slowly.
- **XFMN01**: Octaver **Upper** adds the octave above. Before, it was two octaves of shift.
- **XFMN01**: **hp** and **bp** no longer let unfiltered sound through. Lows disappear, and patches using them get quieter, by up to about 9 dB with a high **cutoff** and a low note. **lp** keeps its level. Fast **cutoff** CV with high **Q** no longer cuts the sound.
- **Crackl**: **sr** CV moves in the same direction as the knob, and the right end is now the coarsest setting.
- **Cheby**: The output limit is ±10 V instead of ±5 V, and turning **drywet** no longer adds up to 3 dB around the middle when **H1** is up.
- **Rain**: Fast filter CV no longer makes the sound blow up or go silent. With such CV the output is up to about 5 dB quieter.
- **Group Delay**: Fractional amounts no longer boost some frequencies, and no old audio bursts out when raising the amount or un-bypassing.
- **Group Delay**: With slow **freq** CV the level stays close to the input. Deep, fast CV can still raise it, but much less than before, and no longer leaves the output stuck at full level. Fast **pinch** CV also sounds different. Nothing changes while the knobs rest.
- **Modulo**: Gain CV stops at the knob maximum (2).
- **Rain / Gurgling / Crackl / XFMN01 / Grainer / Group Delay**: The sound is much closer to 48 kHz at every sample rate. Nothing changes at 48 kHz, except where noted above. At 88.2 kHz and above, Gurgling is about 9 to 12 dB louder.

### Improved

- **Less CPU**: EQ8 and Feedback EQ8 use about a quarter of the CPU with 16 channels, Group Delay about a third with many stages and 16 channels, and Grainer about 30 % less. Delay uses about 40 % less when **tone** is off center, and channels that have been silent for 11 seconds use very little.
- **Delay**: Uses about 2 MB of memory per new module instead of 130 MB.
- **Typing values**: Typing a value for a knob on Seq8, Cheby, Group Delay, XFMN01, NØ!SE//ERR, and Grainer sets the value shown. Most knobs also accept units (120 BPM, 1.5 kHz, -6 dB).
- **Grainer**: **stereo** defaults to 1, so a new module spreads grains across the full width. Existing patches keep their setting.
- **AutoPanTremolo**: Phase defaults to 0°, so a new module pans right away. Existing patches keep their saved phase.

### Fixed

- **Delay Expander**: Tempo stays accurate however long a patch has been open, tap works in every mode, tempo is saved with the patch, and **clock out** no longer gets stuck.
- **Delay**: No clicks when **tone** crosses the center, and no old audio when switching modes. Initialize clears old echoes.
- **Seq8**: 2x and 4x make exactly two and four steps per clock, and timing no longer drifts. Clock and reset also work with signals that stop just above 0 V (up to 0.1 V).
- **EQ8 / Feedback EQ8**: No thump after un-bypassing or re-patching. Presets and Reset All can be undone.
- **AutoPanTremolo / Cheby**: Patching only the right input now feeds both sides.
- **Cheby / Crackl / XFMN01 / NØ!SE//ERR**: No more DC offset at the outputs.
- **Grainer**: Freeze and Reverse mapped to a MIDI button toggle once per press. With only one side patched, bypass now feeds both outputs.
- **Grainer / Rain**: No old reverb after Initialize, after un-bypassing Grainer, or when raising Rain's **reverb** again from 0.
- **Cheby**: No thump when re-patching or un-bypassing with even harmonics up.
- **EQ8 / Feedback EQ8 / Group Delay / Modulo**: Lights go out when the input is unplugged.
- **XFMN01**: **time** reaches the full 5 seconds at 176.4 kHz and above.
- **Module Browser**: EQ8, Feedback EQ8, Modulo, Delay, Group Delay, Cheby, and AutoPanTremolo now show up under Polyphonic.

### Documentation

- Rebuilt every manual page for beginners in English and Japanese, with labelled panels, patch diagrams, and example settings.
- Added pages for the nine new modules.

## [2.0.8] - 2026-06-18

### Improved

- **NØ!SE//ERR**: Freq knob uses equal-octave (log) mapping with Hz display; V/Oct CV trim defaults to `1` for direct sequencer use; Filter Gain taper steepened above unity; saved patches migrate automatically.
- **Rain**: CV input jack positions aligned with panel labels (Reverb / Filter rows).

### Documentation

- **NØ!SE//ERR**: Updated manuals (English / 日本語) for log Freq mapping, V/Oct trim default, and Filter Gain taper.

## [2.0.7] - 2026-05-26

### New Modules

- **Crackl**: Three-voice crackle / texture generator with morphing oscillators, per-voice noise modulation, shared drive and modulo, sample-rate shaping, and mono output.
- **Rain**: 4 HP stereo rain-bed with density, DJ-style filter, Clouds-style reverb, animated panel, and Mid/Side width.
- **Gurgling**: 4 HP stereo bubbling texture with density, clarity, filter-rate, Mid/Side width, and CV on every control.

### Improved

- **Grainer**: Context menu **Pitch knob** — **Repitch** (default) or **Per-grain** for pitch knob/CV on active grains. Grain Length and Reverse remain live-tracked in both modes.
- **AutoPanTremolo**: Stereo phase defaults to 180° with smoother encoder response; pan/tremolo switching is crossfaded for cleaner mode changes.
- **Seq8**: Gate output pulses on every step advance, including steps at 0V CV and on reset to step 1.

### Documentation

- Added MkDocs manuals (English / 日本語) and overview pages for **Crackl**, **Rain**, and **Gurgling**.
- **Grainer**: Streamlined GRAIN LENGTH and DENSITY manual sections (English / 日本語); removed obsolete context-menu entries.
- **Grainer**: Documented **Pitch knob** Repitch / Per-grain modes (English / 日本語).
- **Seq8**: Documented gate behavior independent of CV level (English / 日本語).

## [2.0.6] - 2026-04-20

### New Modules

- **Feedback EQ8**: Stereo 8-band parametric EQ with a bipolar Feedback Amount control that sends part of the EQ output back into the input. Push any band up to color the feedback and drive the module into resonance or self-oscillation, with built-in limiting keeping the loop stable.

### Improved

- **EQ8, Delay, Modulo, Cheby, AutoPan**: Polyphonic inputs with per-channel expansion.
- **Group Delay**: Smoothed modulated parameter updates to reduce zipper noise, and fixed a bug where the sound changed after reopening a patch.
- **Grainer**: Fixed a bug where pressing Freeze reset the reverb state.

## [2.0.5] - 2026-04-04

### New Modules

- **NØ!SE//ERR**: Dual-output noise oscillator with switchable `SIN/SAW` and `RECT/RAND` banks, band-pass shaping, wavefold, drive, and paired outputs for moving between harmonic tone and unstable noise.

### Improved

- **Grainer**: Reduced seam clicks and improved sub-unity pitch quantize behavior.
- **Grainer**: Refined DSP state handling, persistence, and Rack adapter behavior for more consistent patch restore and runtime control.
- **AutoPanTremolo**: Polyphonic audio inputs are now summed per side while the stereo outputs stay fixed at one channel per port.
- **Cheby**: Polyphonic stereo inputs now follow the same summed-input path consistently, with both outputs fixed at one channel per port.

## [2.0.4] - 2026-03-14

### Improved

- **AutoPanTremolo**: The built-in waveform screen is easier to read at high Amount settings, with cleaner spacing inside the display.
- **Seq8**: The output jack layout now matches the panel labeling, with CV on the left and Gate on the right, and the panel artwork has been updated to reflect the final layout.

## [2.0.3] - 2026-02-24

### New Modules

- **AutoPanTremolo**: Stereo auto-pan and tremolo effect with morphable LFO waveforms (Sine/Triangle/Saw/S&H), tempo sync via external clock, and adjustable stereo phase
- **Cheby**: Chebyshev harmonic generator with 8 independent harmonic sliders (H1–H8), dry/wet mix, and optional soft clip output
- **Seq8**: 8-step CV/Gate sequencer with internal tempo (40–200 BPM) and external clock sync (0.25x / 0.5x / 1x / 2x / 4x multiplier)

### Fixed

- **Grainer**: Fixed implementation bug that was converting input audio to mono.
- **Delay**: Fixed typo in panel labeling.
- **All**: Reduced processing load through optimization.


## [2.0.2] - 2026-02-04

### Delay Module

#### Changed
- **Smoother mode switching**: Reduced clicks when changing delay modes
- **Reverse playback refinement**: Cleaner reverse repeats and time changes
- **Modulation updates**:
  - Reverse mode adds chorus-style movement
  - Octave mode uses tremolo-style movement

#### Improved
- **Mode button tooltip**: Shows MOD knob behavior for each mode

#### Fixed
- **DelayExpander clock**: Stable clock pulses at very short delay times

### Grainer Module

#### Added
- **Freeze buffer persistence**: Frozen sample buffer is now saved with your patch and restored on reload

#### Improved
- **Parameter tooltips**: Hover over knobs to see descriptions

#### Fixed
- **Startup stability**: Fixed a crash on startup/exit

### Modulo Module

#### Improved
- **Parameter tooltip**: Modulo Value knob shows formula

---

## [2.0.1] - 2026-01-31

### Delay Module

#### Added
- **Octave Mode**: New delay mode replacing Fade mode
  - Granular pitch shifting for smooth pitch interval transitions
  - Based on Clouds-style resampling
  - No artifacts during transitions
- **DelayExpander Module**: Extended CV control for Delay module
  - CV inputs for Time, Feedback, Mix parameters
  - LED indicators for parameter values

#### Changed
- Replaced Fade mode with Octave mode

### All Modules

#### Added
- **Bypass Support**: All modules with audio input can be bypassed
  - Right-click menu "Bypass" option
  - Audio passes through unprocessed when bypassed
- **Polyphonic Input Support**: All modules now handle polyphonic inputs correctly
  - All polyphonic channels are summed to mono output

### Grainer Module

#### Added
- **Waveform Display Numerical Values**
  - Quant value displayed when adjusted
  - Pitch value displayed when adjusted
  - Real-time visual feedback

---

## [2.0.0] - 2026-01-19

### Initial Release

#### Modules Included
- **Delay** - Digital delay with 4 modes (Repitch/Octave/Reverse/Ping-pong)
- **Grainer** - Real-time granular synthesis processor
- **EQ8** - 8-band stereo parametric equalizer
- **XFMN01** - Cross-FM noise synthesizer
- **Modulo** - Modulo operator effect/utility
- **GroupDelay** - Group delay effect using cascaded all-pass filters

#### Delay Module Features
- **4 Delay Modes**:
  - Repitch: Pitch changes when delay time is modulated
  - Octave: Granular pitch shifting with smooth transitions
  - Reverse: Reverse playback delay
  - Ping-pong: Left-right alternating delay
- **High-Quality DSP**:
  - Hermite interpolation for smooth sample reading
  - Granular pitch shifting in Octave mode
- **Controls**:
  - Time: 1ms to 5 seconds (12 o'clock = 2.5 seconds)
  - Feedback with cross-channel routing
  - Dry/Wet mix control
  - Mode selection
- **CV Inputs**: Time, Feedback, Mix modulation

#### Grainer Module Features
- Granular synthesis with pitch quantization
- LED blinking based on harmonic score
- Advanced randomization controls

#### Technical Highlights
- Clean, professional audio quality
- Low CPU usage
- Stereo processing throughout
- CV modulation support
