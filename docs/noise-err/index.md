# NØ!SE//ERR

A sound source with two outputs that plays as soon as you connect it. Start clean, then break it bit by bit.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Sound source (oscillator) |
| Width | 16 HP |
| Pitch range | 20 Hz – 2 kHz on the knob |
| Waveforms | sin / saw, rect / rand |
| Outputs | Two, one note at a time |

</div>

</div>
</div>

## Quick start

1. Connect **out 1** ((8)) to your audio output. A clean, steady tone means it works.
2. Turn **gain** ((F)) a hair to the right from where it is now. The sound suddenly turns rough. **A tiny move goes a long way.**
3. Double-click **gain** to reset it (fully left is silent). Then turn **wavefold** ((H)) slowly right. The tone twists and turns metallic.
4. Flip the top-left switch ((A)) up to **rect/rand** and move your cable to **out 2**. Turn **freq** ((B)) fully right for a windy roar of noise.

## Follow the arrows

The **dashed arrows** on the panel show which way the sound travels. Large knobs joined by solid lines, such as **cutoff** and **gain**, shape it along the way. The full order is below.

!fig chain

A **sin** wave changing at each stage. The first wave is drawn; the rest are measured from the module.
{ .cap }

The small knobs marked **−|+** ((I)) set how strongly each CV input works. Leave them alone until you patch something in.

## Four waveforms

The top-left switch ((A)) picks a pair. Both waves of the pair play at once, from **out 1** and **out 2**.

!fig waves

Everything except the switch is at its default. Measured from the module.
{ .cap }

They don't look like textbook shapes because they have already passed through the **cutoff** / **Q** filter, which keeps only part of the sound.

| Switch | **out 1** | **out 2** |
|---|---|---|
| **sin/saw** | **sin** — round and clean | **saw** — bright and buzzy |
| **rect/rand** | **rect** — thick and hard | **rand** — moves at random: a rumble at low **freq**, a windy roar at high |

**rand** is very quiet at the default settings. Raise **freq**, or add a little **gain**.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | Wave switch | Selects the pair of waveforms | sin/saw, rect/rand (sin/saw) |
| ((B)) | **freq** | Pitch. 12 o'clock is 200 Hz. The blue light brightens with higher notes | 20 Hz – 2 kHz (261.6 Hz, the note C) |
| ((C)) | **cutoff** | Which part of the sound to keep. 8 o'clock is already about 2 kHz, so work near the left | 20 Hz – 20 kHz (440 Hz) |
| ((D)) | **drive** | Squashes the wave: thicker and louder | 0 – 1 (0) |
| ((E)) | **Q** | How narrow a band to keep. Further right is sharper, like a whistle | 0.5 – 12 (1) |
| ((F)) | **gain** | Level going into **wavefold**. High values fold the wave even with **wavefold** at 0. 8 o'clock is already about ×17 | ×0 – ×10000 (×1) |
| ((G)) | **volume** | Final level, shown by the green light | 0 – 2 (1) |
| ((H)) | **wavefold** | Folds peaks back on themselves. Further right is brighter and more complex | 0 – 1 (0) |
| ((I)) | **−\|+** (5 small knobs) | How strongly each CV input works. No effect at the centre, reversed to the left | −1 – 1 (**freq** 1, others 0) |

## Settings to try

Right-click a knob to type a value.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot bass
<div markdown>

### Folded bass

A thick low note at 110 Hz. **out 1** is smooth, **out 2** buzzes.

!settings bass

Next, move **wavefold** slowly.

</div>
</div>

<div class="recipe" markdown>
!shot wind
<div markdown>

### Whistling wind

Use **out 2**. Wind with a faint sense of pitch.

!settings wind

Move **cutoff** to make it rise and fall.

</div>
</div>

<div class="recipe" markdown>
!shot error
<div markdown>

### Error tone

Use **out 1**. A stuttering rattle, like a machine that got stuck.

!settings error

Lower **freq** to spread the hits further apart.

</div>
</div>
</div>

## Play a melody

!patch melody

Knob positions in the picture:

!settings melody

1. Patch pitch (V/Oct) into the **freq** input ((1)). At its default, the module is in tune with other sound sources.
2. Patch an envelope (a signal that shapes loudness) into the **volume** input ((7)).
3. Turn **volume** ((G)) fully left so it is silent at rest. Then turn the small **−|+** just below it ((I)) to 2–3 o'clock, so the envelope raises the level.
4. Start your sequencer. It works when you hear separate notes.

## Jacks

Values are with the matching **−|+** ((I)) fully right. At the centre the input does nothing. Only **freq** starts fully right.

| | Jack | Signal | **−\|+** |
|---|---|---|---|
| ((1)) | **freq** in | V/Oct: +1 V is one octave up | Yes |
| ((2)) | **drive** in | +1 V adds 0.1 | No |
| ((3)) | **cutoff** in | +5 V adds 4 octaves | Yes |
| ((4)) | **gain** in | +5 V multiplies by 4 | Yes |
| ((5)) | **Q** in | +1 V adds 0.8 | No |
| ((6)) | **fold** in | +1 V adds 0.2 to **wavefold** | Yes |
| ((7)) | **volume** in | +1 V adds 0.2 | Yes |
| ((8)) | **out 1 / out 2** | Audio. Two different waves, not left and right | — |

## Good to know

- **My CV does nothing.** With **−|+** ((I)) at the centre, that input is off. Only **freq**, **drive** and **Q** respond from the start.
- **The sound vanished or is very quiet.** **cutoff** ((C)) is too far from **freq**. Bring it back to 7–8 o'clock, or lower **Q**. **gain** fully left is also silent.
- **It suddenly screams.** **gain** ((F)) is too high. Double-click it to go back to the default.
