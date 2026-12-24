# Modulo

A tiny distortion that cuts tall waves and drops the pieces on the other side. Expect a digital buzz, unlike ordinary distortion.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Effect (distortion) |
| Width | 2 HP |
| In / out | Mono |
| Polyphony | Up to 16 channels, each processed separately |

</div>

## Quick start

1. Patch a sound into **in** ((4)), and **out** ((5)) into your audio output. Start with a smooth, steady tone, such as the **SIN** output of a VCO (a module that makes a basic tone).
2. Turn **mix** ((C)) fully right. By default half of the original is mixed in, which hides the effect.
3. The processed sound is quiet by default, so turn **gain** ((B)) fully right.
4. Turn **% x** ((A)) slowly left. It works when the buzz gets harsher and harsher. It also gets quieter; that is normal.

Once you know the sound, turn **mix** back to about 12 o'clock to blend in the original.

</div>
</div>

!patch basic

## Out one side, in the other

Think of a game where you leave the screen on the right and reappear on the left. A wave that goes too high reappears at the bottom, and one that goes too low reappears at the top. Each jump leaves a sharp edge, and those edges are the buzz.

!fig wrap

Grey is the sound going in, gold is the sound coming out. **% x** is 0.5, **gain** and **mix** are 1, and the input is a ±5 V sine wave. Measured from the module.
{ .cap }

**% x** ((A)) is the height of this band (the shaded area). Turn it left and the band narrows, the wave jumps more often, and the sound gets harsher.

!fig values

Output for the same sine wave, with **gain** and **mix** at 1. Measured from the module.
{ .cap }

Two things worth remembering:

- **Lower % x is also quieter.** The wave shrinks to fit the band.
- **Quiet sounds pass untouched.** A wave that fits inside the band is not changed. A fading note starts harsh and ends with its original tone.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **% x** | Height of the band. Further left is narrower and harsher. 1 is ±2.5 V, 0.5 is ±1.25 V | 0.01 – 1 (0.5) |
| ((B)) | **gain** | Level of the processed sound only. The original is not affected | 0 – 2 (0.5) |
| ((C)) | **mix** | Balance between original and processed. Fully right is processed only | 0 – 1 (0.5) |

The red light at the bottom shows the output level.

## Settings to try

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot octave
<div markdown>

### One octave up

Feed it a sawtooth (saw) wave. At the usual ±5 V level, it sounds exactly one octave higher.

!settings octave

Bring **mix** back to the centre to stack it with the original.

</div>
</div>

<div class="recipe" markdown>
!shot pluck
<div markdown>

### Growling pluck

For notes that fade away, such as bass or strings. The attack growls and the tail returns to normal.

!settings pluck

To keep it rough for longer, turn **% x** left.

</div>
</div>

<div class="recipe" markdown>
!shot grit
<div markdown>

### A layer of grit

Keeps the original and adds a fine rasp. Good on drums and chords.

!settings grit

Set the amount with **mix**.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **% x** in | +1 V adds 0.1. A slow LFO here makes the tone sweep |
| ((2)) | **gain** in | +1 V adds 0.1, up to 2 |
| ((3)) | **mix** in | +1 V adds 0.1 |
| ((4)) | **in** | Audio |
| ((5)) | **out** | Audio |

## Good to know

- **I barely hear anything.** Turn **mix** and **gain** right. Still nothing? The input is too quiet: raise it before Modulo, or turn **% x** left.
- **Lowering % x made it quieter.** That is normal. Raise **gain**; if that isn't enough, boost the sound after Modulo.
- **My chords turn to mud.** If a mixer has already combined the notes, they are all cut together. Patch the polyphonic cable (one cable carrying each note separately) straight into **in**, before any mixer, and each note is processed on its own.
