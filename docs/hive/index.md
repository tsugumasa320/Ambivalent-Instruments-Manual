# Hive

A sound source that plays as soon as you connect it and slowly keeps changing. Patch a sound in, and it becomes an effect that moves that sound instead.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Drone (never-ending sound) source / stereo effect |
| Width | 12 HP |
| Built-in sound | Ten low tones layered into a hum |
| Polyphony | Up to 16 channels, each moving on its own |

</div>

## Quick start

1. It starts sounding right away, so turn down your mixer or speakers first. Connect **out L / out R** ((8)) to your audio output, and nothing else. A low sound, like a ventilation fan or a distant choir, plays and does not stop.
2. Turn **speed** ((I)) fully right. **Within a few seconds, the tone should brighten and darken by itself while the lines on the screen change shape.**
3. Turn **color** ((B)) slowly both ways. Left is broad, like a sung "ah" or "oh". Right is fine-grained and metallic.
4. When you like what you hear, press **freeze** ((C)). The button lights and all movement stops there. Press it again to carry on.

</div>
</div>

!patch basic

With **speed** back at its default, the balance between low and high shifts over 15 to 20 seconds, and the filter shape takes more than a minute to change.
{ .cap }

## Two ways to use it

Inside Hive are a built-in sound and a moving filter, a part that removes some of the highs, mids or lows. The built-in sound is made of ten low tones sounding together. This page calls each of them a voice.

!fig source

The idea, drawn as a sketch.
{ .cap }

Patch a sound into **in L / in R** ((6)) and the built-in sound goes silent. The filter now works on your sound. A single cable feeds both sides.

!patch filter

Sounds that keep going, such as a pad (a long, soft chord) or noise, show the effect best.
{ .cap }

Set the knobs with gold rings to these values, and a flat sound gains movement and stereo width.

!settings filter

If the effect is too strong, turn **sharp** ((D)) left.

**pitch**, **spread** and **detune** ((E))((F))((G)) do nothing in this case. They belong to the built-in sound.

## What color and sharp control

The filter is a row of peaks, which let sound through, and valleys, which remove it.

!fig shapes

Sound passes where the line is high and is removed where it is low. **motion** at 0 %. Measured with noise at the input.
{ .cap }

- **color** ((B)) – How many peaks. Left gives a few wide ones, right gives many fine ones.
- **sharp** ((D)) – How narrow they are. Left removes very little; right leaves only thin, whistling tones.

## Reading the screen

The screen ((A)) shows the shape of the sound coming out. The left half is the left side, the right half is the right side. On both, low sounds are in the middle and high sounds at the outer end.

!fig screen

Drawn in the same layout as the screen. Measured with noise at the input and **speed** at 6x.
{ .cap }

Every 2 seconds the gold line leaves a copy that drifts back, up to about 28 seconds ago. The more the lines differ, the more the sound is moving.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | Screen | The shape of the sound now, and a little earlier. Left half is the left side, right half the right side | |
| ((B)) | **color** | Number of filter peaks. Left is vowel-like, right is metallic | 0 – 100 % (50 %) |
| ((C)) | **freeze** | Stops all movement where it is. The frozen shape is saved with the patch | on / off (off) |
| ((D)) | **sharp** | How narrow the peaks are. Left is a gentle tint, right is a whistle | 0 – 100 % (50 %) |
| ((E)) | **pitch** | Pitch of the built-in sound | −24 – +24 semitones (0) |
| ((F)) | **spread** | How far apart in pitch the ten built-in voices are. Fully left puts them all on one note | 0 – 200 % (100 %) |
| ((G)) | **detune** | How far the built-in voices drift in pitch. Further right is thicker and less stable | 0 – 2 semitones (0.05) |
| ((H)) | **motion** | How far things move. At 0 % the filter shape and the volume of each voice stop. Drifting pitch is set by **detune**. To stop everything, use **freeze** | 0 – 100 % (50 %) |
| ((I)) | **speed** | How fast things move | 0.05x – 10x (1x) |

Think of **motion** as how much, and **speed** as how fast.

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot choir
<div markdown>

### Distant choir

Broad tones slowly trade places. Good as a background layer.

!settings choir

For something darker, turn **pitch** left.

</div>
</div>

<div class="recipe" markdown>
!shot wind
<div markdown>

### Metal wind

Thin tones surface and vanish. Good for sound effects and tension.

!settings wind

If it is too piercing, turn **sharp** left.

</div>
</div>

<div class="recipe" markdown>
!shot note
<div markdown>

### Play a melody

Gathers the ten voices on one pitch for a single thick note. Patch a sequencer's V/Oct into **v/oct** ((1)).

!settings note

At this **pitch**, 0 V plays a C (C3). The sound never stops, so add a VCA after Hive to separate the notes.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **v/oct** in | Pitch of the built-in sound. +1 V is one octave up |
| ((2)) | **color** in | +1 V adds 10 % |
| ((3)) | **sharp** in | +1 V adds 10 % |
| ((4)) | **motion** in | +1 V adds 10 % |
| ((5)) | **speed** in | +1 V is about 1.7 times faster, +4 V is 8 times faster |
| ((6)) | **in L / in R** | Audio. Replaces the built-in sound. Either one alone feeds both sides |
| ((7)) | **freeze** in | Holds all movement while a gate signal (1 V or more) is present |
| ((8)) | **out L / out R** | Audio |

## Right-click menu

| Item | What it does | Default |
|---|---|---|
| **Balance** | Which of the built-in voices are louder. Further left favours the low ones | 0 % |
| **Width** | Stereo width. At 0 % both sides are the same | 100 % |
| **Even out loudness** | Makes up for the volume the filter removes. When off, turning **sharp** up makes the sound quieter | On |
| **FFT resolution** | How finely the filter works. Smaller numbers are coarser but delay the sound less | 4096 |
| **Saw edge** | Brightness of the built-in sound. **Soft** is rounder and darker | Bright |
| **Output mode** | **Crossfeed** blends the sides a little. **Side only** keeps only what differs between them. **Left only** / **Right only** use one side | Normal |

## Good to know

- **Nothing seems to move.** The default movement is very slow. Turn **speed** ((I)) right. If **freeze** ((C)) is lit, press it to turn it off.
- **pitch does nothing.** With a cable in **in L / in R** ((6)), the built-in sound is silent. Unplug it.
- **My sound almost disappears.** With **color** to the left and **sharp** to the right, the peaks can miss your sound. Bring **sharp** ((D)) back to the left of 12 o'clock.
- **My sound comes out late.** The output is delayed by about 0.09 s. For rhythmic sounds, choose a smaller **FFT resolution** in the right-click menu.
