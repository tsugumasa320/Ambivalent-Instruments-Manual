# Gurgling

A sound source that keeps bubbling and dripping. Patch the outputs and it plays, from quiet drops to a rolling boil.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo sound source (ambience) |
| Width | 4 HP |
| Inputs needed | None. It plays as soon as it is patched |
| Behaviour | Always different, never loops |

</div>

## Quick start

1. **Turn your mixer down first**, then patch **out L / out R** ((5)). The default sound is quite loud and rough.
2. Turn **clarity** ((B)) left to around 11 o'&#99;lock (40 %). **You should hear softer, rounder bubbles.**
3. Turn **density** ((A)) both ways and listen to the number of bubbles change.
4. Raise **freq** ((C)) slowly to around 9:30 (25 %). The bubbles get busier and change pitch faster.

</div>
</div>

!patch basic

## More bubbles, rougher bubbles

!fig knobs

Each box is 4 seconds. Bubbles sound where the wave spikes. Measured.
{ .cap }

**clarity** ((B)) matters most. Keep it below about 60 % if you want it to sound like water.

**freq** ((C)) is how fast the bubbles change pitch. The higher it is, the more frantic they get. Too high also makes the sound loud and rough.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **density** | Number of bubbles. Sparse to the left, non-stop to the right | 0 – 100 % (30 %) |
| ((B)) | **clarity** | Loudness and roughness. Despite the name, right is louder and more distorted, left is quieter and rounder. 0 % is silent | 0 – 100 % (100 %) |
| ((C)) | **freq** | How fast the pitch of the bubbles changes, not the pitch itself. Too far right sounds rough | 0 – 100 % (10 %) |
| ((D)) | **width** | Stereo spread. Fully left gathers everything in the middle | 0 – 2 (1) |

The drawings along the left edge are decoration only.

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot drips
<div markdown>

### Cave drips

Two or three drops a second. Add a long reverb afterwards and you are in a cave.

!settings drips

</div>
</div>

<div class="recipe" markdown>
!shot bubbles
<div markdown>

### Fish tank

Small bubbles that never stop. Layer it with [Rain](../rain/index.md) for water running down a gutter.

!settings bubbles

</div>
</div>

<div class="recipe" markdown>
!shot boil
<div markdown>

### Boiling pot

Violent bubbling with deep thumps and distortion. With **density** at 100 %, the bubbles pile up, so it distorts even at the same **clarity**.

!settings boil

This one is loud, so watch your volume.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **dens** in | +1 V adds 10 % |
| ((2)) | **clarity** in | +1 V adds 10 % |
| ((3)) | **freq** in | +1 V adds 10 % |
| ((4)) | **width** in | +1 V adds 0.2 |
| ((5)) | **out L / out R** | Audio |

## Good to know

- **It crackles and distorts.** Turn **clarity** ((B)) down to about 40 %. If it still crackles, bring **freq** ((C)) below 30 %.
- **I can hardly hear it.** **clarity** is too low. Below 10 % the sound is very quiet.
- **The level jumps around.** Every bubble has its own volume. Add a compressor afterwards if you want it even.
