# Crackl

The crackle of an old record, the grit of a radio: Crackl makes small noises like these. It needs no input: connect it and it plays.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Sound source (noise) |
| Width | 16 HP |
| Sounds | Three, layered (A, B, C) |
| Output | Mono |
| Inspired by | *Velvet Sunset* by manual |

</div>

</div>
</div>

## Quick start

1. Connect **out** ((4)) to your mixer or audio output. You hear a faint sizzle. **It is very quiet by default, so don't turn your speakers up yet.**
2. Turn **modulo** ((C)) slowly right. The sound gets louder and clearer.
3. Move the three **freq** sliders ((F)) to different heights. What sounded like one tone splits into three.
4. Raise any **n.mod** ((G)) to 12 o'clock. The pitch falls apart into gritty noise.

!patch basic

It plays without the LFO, too. Patch a slow LFO into the **n.mod** input ((8)) of C and the grit changes by itself.

## How one voice works

A, B and C on the panel each make their own sound. One of them is called a voice.

A voice is a steady tone multiplied by a level that jumps around at random. Every jump makes a little click.

!fig voice

The idea, drawn as a sketch.
{ .cap }

The top row (**drive**, **modulo**, **sr**, **out**) acts on all three voices together. The sound goes through **drive** → **modulo** → **sr** → **out**, not left to right.

## modulo: how loud, how gritty

**modulo** ((C)) sets a ceiling. Anything above it is cut off and reappears at the bottom. Turning left lowers the ceiling, so the wave is cut more often. That is why **left is quiet and gritty, right is loud and clear**. It is never fully off, even at the far left.

!fig modulo

All other knobs at their defaults. Measured from the module, at moments that show the difference clearly.
{ .cap }

## sr: rougher to the right

**sr** ((B)) makes the sound coarse, like an old game console. It runs backwards compared with other knobs: **far left (1) is the clean sound**. Turn right and the displayed number falls as the sound breaks up.

!fig sr

One voice only, with **modulo** at 1. Compare the size of the steps. Measured from the module, at moments that show the difference clearly.
{ .cap }

The far right is the roughest. You can hardly tell the original pitch any more.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **drive** | Squashes the voices: stronger and harder | 0 – 1 (0) |
| ((B)) | **sr** | Coarseness. Clean at the far left, rougher to the right | 1 – 0 (1) |
| ((C)) | **modulo** | Left is quiet and gritty, right is loud and clear | 0 – 1 (0) |
| ((D)) | **out** | Final level | 0 – 2 (1) |
| ((E)) | **harm** | Brightness. Round at the left, a little brighter at 12 o'clock, a hard buzz at the right | 0 – 1 (0) |
| ((F)) | **freq** | Pitch. The middle is about 600 Hz. Low down, pitch turns into separate ticks; the very bottom is silent | 0 – 1 (0.5), which is 0 – 10 kHz |
| ((G)) | **n.mod** | How often the level jumps. Up to 9 o'clock it stays near 30 times a second; at 12 o'clock it reaches about 600 and becomes noise | 0 – 1 (0.1) |
| ((H)) | **gain** | Level of that voice. 0 mutes it | 0 – 1 (0.5) |

## Settings to try

Values are what you see when you hover over a knob. For **freq**, 0 is the bottom of the slider and 1 the top.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot fire
<div markdown>

### Fireplace

Low pops and crackles. Lay it quietly behind soft chords.

!settings fire

For more crackle, turn **n.mod** to 10 o'clock.

</div>
</div>

<div class="recipe" markdown>
!shot hiss
<div markdown>

### Sandstorm

A curtain of fine, high noise. Put a VCA (a module that opens and closes the level) after **out**, open it with a short envelope, and it works as a hi-hat.

!settings hiss

If it hurts, lower all three **freq** sliders.

</div>
</div>

<div class="recipe" markdown>
!shot radio
<div markdown>

### Broken radio

Coarse digital noise with scraps of low tone inside.

!settings radio

Move **sr** slowly, as if searching for a station.

</div>
</div>
</div>

## Jacks

On every input, +1 V adds 0.2 to the knob's value.

| | Jack | Signal |
|---|---|---|
| ((1)) | **drive** in | Same as the knob |
| ((2)) | **sr** in | Same as turning the knob right: positive voltage makes the sound rougher. +1 V moves it by 0.2 |
| ((3)) | **modulo** in | Same as the knob |
| ((4)) | **out** | Audio (mono) |
| ((5)) | **freq** in<br>A, B, C | Same as the slider. Not V/Oct |
| ((6)) | **gain** in<br>A, B, C | Level of that voice |
| ((7)) | **harm** in<br>A, B, C | Brightness of that voice |
| ((8)) | **n.mod** in<br>A, B, C | Grit of that voice |

## Good to know

- **It's too quiet.** Turn **modulo** ((C)) right. If that isn't enough, raise **out** ((D)).
- **I can't play a melody.** **freq** shapes the texture of the noise; it does not follow musical notes.
