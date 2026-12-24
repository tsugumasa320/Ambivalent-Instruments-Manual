# Rain

A sound source that rains without stopping. Patch the outputs and it plays; four knobs take it from drizzle to downpour.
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
| Output | Stereo, with separate rain on each side |

</div>

## Quick start

1. Turn your mixer down, then patch **out L / out R** ((5)). You hear steady rain right away.
2. Set how hard it rains with **density** ((A)).
3. Turn **lp/hp** ((B)) left to around 9 o'&#99;lock. **It should now sound muffled, like rain heard from indoors.**
4. Raise **reverb** ((C)) to place it in a larger space.

</div>
</div>

!patch basic

## Muffled or light

**lp/hp** ((B)) changes the character of the rain more than any other knob.

!fig tone

The higher the line, the stronger that pitch. Blue: knob at 9 o'&#99;lock (0.2). Gold: knob at 4 o'&#99;lock (0.9). Measured.
{ .cap }

Turning left removes the highs: muffled rain, heard from indoors. Turning right removes the lows: a light drizzle.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **density** | How hard it rains. Further right is louder, 0 is silent | 0 – 1 (0.5) |
| ((B)) | **lp/hp** | Brightness. Left (lp, low-pass) removes highs and muffles; right (hp, high-pass) removes lows and thins. Centre leaves it unchanged | 0 – 1 (0.5) |
| ((C)) | **reverb** | Amount of room sound | 0 – 1 (0.2) |
| ((D)) | **width** | Stereo spread. Fully left gathers everything in the middle, right spreads it out. The volume changes too | 0 – 2 (1) |

The drawings along the left edge are decoration only.

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot window
<div markdown>

### Rain outside

Muffled rain, heard from inside a room. Sits well behind music. Cutting the highs makes it quieter, so **density** is set high to compensate.

!settings window

</div>
</div>

<div class="recipe" markdown>
!shot drizzle
<div markdown>

### Drizzle

Light, wide rain with no low end. Easy to layer over a bass and kick.

!settings drizzle

</div>
</div>

<div class="recipe" markdown>
!shot storm
<div markdown>

### Storm

Strong, low and wide. Set an LFO to about 0.1 Hz (once every 10 seconds) and patch it into **dens** ((1)) to make the rain swell like gusts of wind.

!settings storm

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **dens** in | +1 V adds 0.1 to **density** |
| ((2)) | **lp/hp** in | +1 V adds 0.1 |
| ((3)) | **rbv** in | +1 V adds 0.1 to **reverb** |
| ((4)) | **width** in | +1 V adds 0.2 |
| ((5)) | **out L / out R** | Audio |

## Good to know

- **It is too loud.** Turn **density** ((A)) down. Turning **width** right also makes it louder.
- **I can't hear single drops.** The sound is one continuous wash. Layer [Gurgling](../gurgling/index.md) on top for drips.
