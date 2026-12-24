# GroupDelay

Spreads out the high and low parts of a sound so they arrive at slightly different times. A short drum "tok" becomes a stretched "pyew".
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect |
| Width | 6 HP |
| Works best on | Kick, snare, percussion |
| Polyphony | Up to 16 channels, each processed on its own |

</div>

## Quick start

1. Patch a **short, punchy sound** such as a kick or snare into **in L** ((4)) and take **out L / out R** ((5)). Keep it repeating once or twice a second, for example from a clock, so you can hear the change as you turn the knobs.
2. The default settings change very little. Turn **freq** ((A)) to half past 9 (about 110 Hz) and **amount** ((B)) to 12 o'&#99;lock (16).
3. Turn **pinch** ((C)) almost fully left (1). **The start of the sound should now sweep downwards: "pyew".**
4. Turn **freq** slowly and listen to the stretched part change pitch.

</div>
</div>

!patch basic

Knobs shown as they are after step 3.
{ .cap }

## Why it goes "pyew"

A short hit contains high and low pitches, all at once. This module delays the pitches closest to **freq** ((A)) the most, so they spread out and arrive one after another.

!fig zap

Fast wiggles are high pitches, slow waves are low ones. Measured with **freq** at about 110 Hz, **amount** 16, **pinch** 1.
{ .cap }

Nothing repeats, unlike an echo. You will hardly hear a change on sustained sounds, so try it on percussion.

## What the three knobs do

!fig knobs

Blue and gold differ only in that one knob. The further a line reaches to the right, the later that pitch arrives. Measured.
{ .cap }

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **freq** | The pitch that is delayed most. Left for lows, right for highs | 20 Hz – 20 kHz (632 Hz) |
| ((B)) | **amount** | Strength. Further right stretches the sound longer. 0 stretches nothing. The number is how many filters are stacked | 0 – 32 (4) |
| ((C)) | **pinch** | Left stretches a wide range together, right makes only the area around **freq** ring for longer | 0.5 – 16 (5.15) |
| ((D)) | **− / +** (three small knobs) | From top to bottom: how strongly CV moves **freq**, **amount** and **pinch**. No effect at the centre, reversed to the left | −1 – +1 (0) |

Ignore the small knobs ((D)) until you patch a CV. The red light at the top right shows the output level.

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot zap
<div markdown>

### Zap kick

An electro-style kick with a trailing low end. The shorter and clickier the input, the stronger the effect.

!settings zap

If the tail is too long, turn **amount** down.

</div>
</div>

<div class="recipe" markdown>
!shot laser
<div markdown>

### Laser and droplets

The midrange trails for about 0.1 s. Turns snares and rimshots into sound effects.

!settings laser

**freq** stays at its default. Turn it to change the pitch of the droplet.

</div>
</div>

<div class="recipe" markdown>
!shot punch
<div markdown>

### Just a little rounder

Softens a hard attack and lets the low end ring very slightly longer. The original character stays.

!settings punch

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **freq** in | +1 V raises it by about one octave |
| ((2)) | **amount** in | +1 V adds 6.4 |
| ((3)) | **pinch** in | +1 V adds 1.55 |
| ((4)) | **in L / in R** | Audio. If only one is patched, it feeds both sides |
| ((5)) | **out L / out R** | Audio |

These amounts apply with the matching small knob ((D)) fully right.

## Right-click menu

- **Freq CV Filter** (default: on) – Smooths sudden changes at the **freq** input. Turn it off for fast modulation.

## Good to know

- **I can't hear a difference.** Feed it a short percussive sound and set **amount** ((B)) to 16 and **pinch** ((C)) to 1. Then set **freq** ((A)) to about half past 9 for a kick, or 11 o'&#99;lock for a snare.
- **CV does nothing.** The small knob ((D)) is still at its centre. Turn it right.
- **The kick feels late.** That is the low end being delayed. Lower **amount** or **pinch**, or raise **freq**.
- **The volume changes as I turn amount.** At in-between values such as 4.5, some pitches get quieter. Right-click the knob and type a whole number to avoid this.
