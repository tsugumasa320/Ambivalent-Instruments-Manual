# Glitch Osc

Two tones that never stop and bend each other's pitch. One big knob takes you from a clean chord to a broken machine.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Sound source (stereo) |
| Width | 6 HP |
| Pitch range | C0 – C8 (16 Hz – 4.2 kHz) |
| Output | One tone at **out L**, the other at **out R** |
| Polyphony | Up to 16 channels |

</div>

## Quick start

!!! warning "It starts loud and never stops"
    Turn down your mixer or speakers before connecting it.

1. Connect both **out L** and **out R** ((7)) to your audio output. A slightly growling chord plays and does not stop.
2. Turn **cross** ((B)) and **chaos** ((G)) fully left. **You should hear one clean, steady note on each side.**
3. Turn **cross** slowly right. Around 11 o'clock it starts to growl, at 1:30 it turns metallic, and fully right it is close to noise.
4. Stop anywhere and turn **interval** ((D)). The tone on the right changes pitch, and the tangle changes with it.

</div>
</div>

!patch basic

## Two voices pulling at each other

Inside are two tones that keep sounding by themselves. This page calls them the left voice and the right voice. The wave of one rapidly shakes the pitch of the other, and the shaken voice shakes the first one back.

!fig loops

The idea, drawn as a sketch.
{ .cap }

- **pitch** ((C)) – Pitch of the left voice. The right voice moves along with it
- **interval** ((D)) – How far the right voice is from the left
- **cross** ((B)) – How hard they bend each other

## From clean to broken

!fig path

Left column: about 15 ms of the wave. Right column: a few separate spikes mean a clean sound; the more the graph fills up, the closer to noise. Measured with **chaos** at 0 % and everything else at its default.
{ .cap }

Not sure where to go? Try the knobs in this order.

1. **cross** ((B)) – tangles the voices. This makes the biggest change
2. **interval** ((D)) – in-between values make the tangle more complex
3. **dirt** ((F)) – distorts, for a brighter and rougher sound
4. **chaos** ((G)) – shakes the pitch at random

To get back to two clean notes, turn **cross** and **chaos** fully left and bring **dirt** down to its default of 30 % or less.

## Playing notes

**fb** ((E)) decides whether the sound lasts. **12 o'clock is the dividing line**: to the right it keeps sounding, to the left it fades away.

!fig fb

The same gate signal plays all three rows; only the **fb** knob differs. Left voice, measured.
{ .cap }

!patch melody

1. Turn **fb** ((E)) to 11 o'clock, **cross** ((B)) to about half past 9 (25 %) and **chaos** ((G)) fully left (gold rings in the picture). The sound stops.
2. Patch your sequencer's V/Oct into **v/oct** ((1)) and its gate into the **fb** input ((3)).
3. **You should hear only the notes you play, each fading soon after its gate ends.** The shorter the gate, the more it sounds like a pluck.
4. The closer **fb** is to 12 o'clock, the longer the notes ring. Low notes ring longer than high ones, so if they run together, turn **fb** a little to the left.

To play in tune with other instruments, keep **chaos** at 0 % and lower **cross** further. At 15 % or less it is almost exact. At 25 % the left voice is slightly flat, and at the default 42 % it is about a semitone flat.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | Screen | Both waves: thick white is left, thin gold is right. The more ragged they look, the more broken the sound | |
| ((B)) | **cross** | How hard the two voices bend each other's pitch | 0 – 100 % (42 %) |
| ((C)) | **pitch** | Pitch. Both voices move together | C0 – C8 (C4) |
| ((D)) | **interval** | How far the right voice is from the left. 12 o'clock is the same pitch | −48 – +48 semitones (+7) |
| ((E)) | **fb** | How strongly the sound keeps itself going. Left of 12 o'clock (100 %) it dies away | 0 – 150 % (110 %) |
| ((F)) | **dirt** | Distortion. Left is round, right is bright and rough | 0 – 100 % (30 %) |
| ((G)) | **chaos** | How far the pitch wanders at random. Both voices move together | 0 – 100 % (20 %) |
| ((H)) | **fm amt** | Strength of the **fm** input ((6)). None at 12 o'clock, reversed to the left. Ignore it if **fm** is unused | −100 – +100 % (+20 %) |

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot soft
<div markdown>

### Soft pair

Two round notes an octave apart, one on each side. Good for drones and bass.

!settings soft

Raise **cross** a little at a time to add some growl.

</div>
</div>

<div class="recipe" markdown>
!shot pluck
<div markdown>

### Pluck

Patch a short gate signal into the **fb** input ((3)) for notes like a plucked string.

!settings pluck

With **cross** at around 60 %, it sounds like struck metal instead.

</div>
</div>

<div class="recipe" markdown>
!shot broken
<div markdown>

### Broken machine

Low, twitching and irregular. Use it for sound effects or rough rhythms.

!settings broken

To keep a hint of pitch, turn **cross** left.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **v/oct** in | Pitch of both voices. +1 V is one octave up |
| ((2)) | **interval** in | Pitch of the right voice only. +1 V is one octave up |
| ((3)) | **fb** in | +1 V adds 10 %. Patch a gate signal or an envelope here to hear only the notes you play |
| ((4)) | **cross** in | +1 V adds 10 % |
| ((5)) | **chaos** in | +1 V adds 10 % |
| ((6)) | **fm** in | Shakes the pitch of both voices. +1 V is one octave with **fm amt** at 100 %, about 2.4 semitones at the default 20 % |
| ((7)) | **out L / out R** | Audio: the left voice and the right voice |

The number of polyphonic channels follows **v/oct**, **interval** or **fm**, whichever has the most.

## Right-click menu

| Item | What it does | Default |
|---|---|---|
| **Screen** | Cosmetic only: draws the screen in coarse pixels | Smooth |
| **Snap pitch and interval** | Makes the **pitch** and **interval** knobs move in semitones or octaves | Off |
| **Shift interval** | Moves the right voice up or down by up to 4 more octaves | Off |
| **Cross direction** | **Both ways** bends both voices. The other two bend only one, for a calmer sound | Both ways |
| **Cross and chaos bend** | How **cross** and **chaos** bend the pitch. **Loop time (linear)** is gentler and stays closer to the original pitch | Pitch (exponential) |
| **Chaos speed** | How fast **chaos** moves. With **Audio (noise)** you hear it as grit | Medium (1.2 Hz) |
| **Chaos direction** | **Up only** lets the pitch wander above the note but not below it | Up and down |
| **Extra drive** / **Extra fold** | Distortion added to **dirt**. **drive** makes the wave squarer, **fold** adds many high tones | 0 % |
| **Loop clipping** | **Soft** rounds the tone slightly | Hard |
| **Loop tuning** | With **Lo-fi**, high notes go out of tune in steps | Accurate |
| **Oversampling** | Keeps high notes clean. At **2x**, turning **dirt** above 40 % uses more CPU. **Off** uses less | 2x |
| **Keep the 2.1 sound** | For patches made with old test versions. Leave it off | Off |

## Good to know

- **It won't stop.** That is normal. Follow "Playing notes", or add a VCA after it.
- **There is no sound.** **fb** ((E)) is left of 12 o'clock. Turn it right, or patch a gate signal into the **fb** input ((3)). A very short trigger is not enough.
- **I hear only one voice.** **out L** carries only the left voice. Connect **out R** too, or combine both in a mixer.
- **My melody is out of tune.** Turn down **cross** ((B)) and **chaos** ((G)).
