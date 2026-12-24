# Seq8

A sequencer that sends out eight values in turn, then repeats. Patch it to an oscillator for a short melody, or to a filter for a rhythmic change in tone.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Sequencer (makes no sound by itself) |
| Width | 8 HP |
| Steps | 8 |
| Speed | 40 – 200 BPM, or an external clock |
| Output | Mono, 0 – 10 V |

</div>

## Quick start

1. Patch **cv** ((3)) to an oscillator's **V/Oct** input, and the oscillator to your audio output. All eight steps start at the same value, so you hear one steady pitch.
2. Right-click **S2** ((A)), the second slider from the top. Type `1` and press Enter. Each name is printed **below** its slider.
3. Do the same for **S5**, the fifth from the top, with `0.25`. **The light moves down the sliders, and the pitch rises on S2 and S5.**
4. Move **tempo** ((B)) right to go faster.

</div>
</div>

!patch first

## cv and g&#97;te

!fig steps

One lap with the sliders at different values. Gold is **cv**, green is **g&#97;te**. **tempo** is at its default, 120 BPM. Measured from the module.
{ .cap }

- **cv** ((3)) holds the value of the slider that is lit. Fully left is 0 V, fully right is 10 V.
- **g&#97;te** ((4)) sends one short pulse each time the step changes, even when the value is 0 V.

## Make a melody

With V/Oct, 1 V is one octave. The whole slider covers ten octaves, so **you only need the far left part (0 – 2 V)**.

!fig octave

That's hard to set by hand. Right-click a slider and type the value instead.

| Note | Type this | Note | Type this |
|---|---|---|---|
| C | 0 | G | 0.58 |
| D | 0.17 | A | 0.75 |
| E♭ | 0.25 | B♭ | 0.83 |
| E | 0.33 | B | 0.92 |
| F | 0.42 | high C | 1 |

This assumes your oscillator plays C at 0 V. Retuning the oscillator moves every note.

### Separate the notes

Use **g&#97;te** to start an envelope (a module that shapes volume over time), and let it open and close a VCA.

!patch basic

This shows the cables only. Keep the slider values you set above.
{ .cap }

The **g&#97;te** pulse is very short, about 0.001 seconds. On the envelope, set **attack** to its shortest and turn up **decay** and **release**. Otherwise you may hear only a click.

### Loop fewer than eight steps

You need a clock divider, a module that passes on only some of the pulses.

1. Patch your clock straight into **sync** ((1)) and set **tempo** ((B)) to the centre (**1x**).
2. Patch the same clock into the divider, and its every-4th-pulse output (often marked ÷4) into **reset** ((2)). **The loop is now four steps, S1 to S4.**

## Two jobs for tempo

What **tempo** ((B)) does depends on whether anything is patched into **sync** ((1)).

!fig tempo

- **Nothing in sync:** it runs at its own speed, one step per beat.
- **Clock in sync:** it follows the clock. At **1x**, in the centre, each pulse moves one step. Move right for twice or four times the speed, left for a half or a quarter.

The two faster settings first measure the gap between pulses, so the very first pulse moves just one step. Send a pulse to **reset** ((2)) to line up the start.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **S1 – S8** | The value **cv** sends on each step. The current step lights up | 0 – 10 V (0 V) |
| ((B)) | **tempo** | Speed. Becomes a multiplier when a clock is patched into **sync** | 40 – 200 BPM (120 BPM)<br>0.25x – 4x (1x) |

## Settings to try

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot bass
<div markdown>

### Bass line

C, C, high C, C, E♭, C, G, F. Use the patch from "Separate the notes" above.

!settings bass

Tune the oscillator down for a bass sound.

</div>
</div>

<div class="recipe" markdown>
!shot filter
<div markdown>

### Moving tone

Run an oscillator through a filter to your audio output, and patch **cv** to the filter's **cutoff** input. The held note brightens step by step, then darkens again.

!settings filter

No change? Turn up the CV amount on the filter. Too strong? Turn it down.

</div>
</div>

<div class="recipe" markdown>
!shot slow
<div markdown>

### Slow changes

Patch a clock that pulses once per beat into **sync**, and **cv** to the **wet** input of [Delay](../delay/index.md). Turn the **wet** knob on Delay fully left. The amount of echo changes every two beats.

!settings slow

**tempo** reads **0.5x** once the clock is patched in.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **sync** in | A clock. While patched, the built-in tempo stops and steps follow the pulses |
| ((2)) | **reset** in | A trigger returns to **S1** and also fires **g&#97;te** once |
| ((3)) | **cv** out | Value of the current step, 0 – 10 V |
| ((4)) | **g&#97;te** out | A short pulse on every step (10 V, about 1 ms) |

## Good to know

- **The sound never changes.** All eight steps start at 0 V. Move one of the sliders.
- **The pitch is far too high, or I hear nothing.** The sliders are too far right. For V/Oct, stay between 0 and 2 V.
- **The light is stuck.** With a cable in **sync**, it waits for pulses. Start your clock or unplug the cable.
- **It's out of step with another sequencer.** Send the same trigger to **reset** on both.
