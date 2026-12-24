# Refractor

A reverb adds the lingering sound of a room. This one changes as it fades: it can climb in octaves, ring like a bell, turn rusty and more. Choose from six modes.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect |
| Width | 8 HP |
| Modes | clean / rectify / warp / ring / pitch / grain |
| Reverb length | 0.2 – 30 s |
| Factory presets | 8 |
| Polyphony | Up to 16 voices, each with its own reverb |

</div>

## Quick start

1. Patch a synth or other sound into **in L / in R** ((5)), and **out L / out R** ((6)) to your audio output. For a mono sound, **in L** alone is enough. No source yet? Use **Gurgling** with the drip settings from [Getting started](../guide.md).
2. Play one short note and stop. With Gurgling, wait for a drip. **You should hear brighter copies climb an octave at a time as the sound fades away.**
3. Turn **shimmer** ((A)) fully left and listen again. The climbing stops and you hear a normal reverb.
4. Put **shimmer** back to 12 o'clock and turn **space** ((C)) right to 3 o'clock. The reverb gets bigger and longer.

</div>
</div>

!patch basic

All knobs at their defaults. If the effect is hard to hear, turn **mix** ((G)) right for more reverb and less of the original.
{ .cap }

## shimmer or space?

Inside a reverb, sound goes around many times and gets quieter. **shimmer sets how much the sound changes on each trip. space sets how big and how long the reverb is.**

!fig knobs

The reverb of one short note in **pitch** mode, measured. The upper row climbs to higher notes; the right column lasts longer.
{ .cap }

- The higher **shimmer** is, the sooner the original note is replaced by the changed sound. The reverb also seems shorter.
- **space** moves room size and reverb length together. Hover over the knob to see the actual size and time in seconds.
- For a long tail with just a little sparkle, raise **space** and lower **shimmer**.

## The six modes

Press the **mode** button ((B)) to step to the next mode, or click a mode name directly. The same short note turns into six different reverbs:

!fig modes

Each at **shimmer** 50 %, **space** 55 % and **pitch** at its default position. Measured.
{ .cap }

What the **pitch** knob ((E)) does depends on the mode.

| Mode | What you hear | What the **pitch** knob does |
|---|---|---|
| **clean** | A plain reverb. **shimmer** has no effect either | Nothing |
| **rectify** | Rough and distorted, like rusty metal | How much of the reverb is distorted, from 1/8 to all of it |
| **warp** | Same note, but thicker and buzzier | How strong the buzz is |
| **ring** | **pitch** knob right of 1 o'clock: bells and metal. Left of 10 o'clock: the reverb pulses louder and softer (tremolo) | Speed of the movement, 0.5 Hz – 4.1 kHz |
| **pitch** | The note moves up or down in steps, one step per trip | Size of each step, −2 to +2 octaves |
| **grain** | Like **pitch**, but scattered into small grains. A cloud of sound | Size of each step, −2 to +2 octaves |

In **ring**, more **shimmer** makes the pulse deeper. At 25 % it is a gentle wobble; at 100 % the reverb drops to silence between pulses.

Not sure? Start with **pitch** and **grain**. **rectify** and **warp** are good for roughing up drums and bass.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **shimmer** | How strongly the chosen effect acts each time the sound goes around. The lit ray gets thicker with it | 0 – 100 % (50 %) |
| ((B)) | **mode** | Type of effect | 6 modes (pitch) |
| ((C)) | **space** | Room size and reverb length. Left is a small box, right is an enormous space | 0 – 100 % (55 %, about 3.9 s) |
| ((D)) | **freeze** | Press to hold the current reverb. Press again to release. Reopening the patch also releases it | (off) |
| ((E)) | **pitch** | Depends on the mode; see the table above | Depends on the mode (+12 semitones, one octave up) |
| ((F)) | **damp** | How quickly high sounds fade. Further right is rounder and softer | 0 – 100 % (40 %) |
| ((G)) | **mix** | Balance of original sound and reverb. Fully left is only the original, fully right only the reverb | 0 – 100 % (40 %) |

### Hold a chord and play over it

Play a chord and press **freeze** ((D)) while it rings. The reverb keeps sounding and the arcs beside **space** turn light blue.

New notes do not enter the held reverb; you hear them dry on top. With **mix** fully right there is no dry sound, so keep it around 12 o'clock.

While holding, turn **space** right to lower the pitch of the held reverb, or left to raise it. It stays there until you turn **space** back. The volume stays about the same.

To hold a sound unchanged for a long time, use **clean**, **pitch** or **grain**. In **rectify**, **warp** and **ring**, the held reverb keeps changing slowly.

## Factory presets

Right-click the Refractor panel and open **Preset**. Eight presets are listed under **Factory presets**. Clicking one sets every knob, and replaces your right-click menu settings too.

| Name | Mode | Sound |
|---|---|---|
| **Octave shimmer** | pitch | Sparkle climbing in octaves. Try this one first |
| **Fifth cathedral** | pitch | A grand cathedral climbing in fifths (C up to G) |
| **Sinking choir** | pitch | Dark and heavy, sinking in octaves |
| **Grain cloud** | grain | A wide cloud of high, drifting grains |
| **Bell hall** | ring | A metallic, bell-like tail |
| **Tremolo room** | ring | A room that pulses about four times a second |
| **Rusted plate** | rectify | Short, rusty and rough |
| **Plain hall** | clean | A hall with no extras |

## Settings to try

Three of the factory presets. Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot choir
<div markdown>

### Sinking choir

Notes sink an octave at a time and leave a shadow like a low choir. For high melodies and slow chords.

!settings choir

If the low end builds up, lower **shimmer**.

</div>
</div>

<div class="recipe" markdown>
!shot grain
<div markdown>

### Grain cloud

Each note scatters into high grains that drift like a cloud. For sparse, single notes.

!settings grain

Too bright? Turn **damp** right.

</div>
</div>

<div class="recipe" markdown>
!shot tremolo
<div markdown>

### Tremolo room

The reverb swells and fades about four times a second. For electric piano, organ and held notes.

!settings tremolo

For a clearer pulse, turn **mix** right. Turn **pitch** right for a faster pulse, which eventually becomes bell tones.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **space** in | +1 V adds 10 % |
| ((2)) | **shimmer** in | +1 V adds 10 % |
| ((3)) | **v/oct** in | In **pitch** and **grain**, +1 V raises it one octave. Knob and jack together stop at ±2 octaves, so set **pitch** to 12 o'clock (0) for the widest range. In **ring**, +1 V doubles the speed. In **rectify** and **warp**, +1 V equals turning the knob 10 % right |
| ((4)) | **freeze** in | Each trigger switches freeze on or off |
| ((5)) | **in L / in R** | Audio. **in L** alone feeds both sides |
| ((6)) | **out L / out R** | Audio |

## Right-click menu

You can ignore this at first. Open it when you want to set size and length separately.

| Item | What it does | Default |
|---|---|---|
| **Room size** | Changes only the size of the room | ×1.15 |
| **Decay time** | Changes only the length of the reverb | about 3.9 s |
| **Low decay** | Reverb length of low sounds compared with the middle range (×0.5 – ×2) | ×1 |
| **Pre-delay** | Gap before the reverb starts. Longer keeps the original sound clearer (0 – 250 ms) | 10 ms |
| **Output level** | Overall volume | 0 dB |
| **Pitch interval** | Sets **pitch** to an octave, a fifth and so on | +1 oct |
| **Quantize pitch to semitones** | Snaps **pitch** and **grain** to whole semitones | On |
| **Space CV amount / Shimmer CV amount** | How strongly jacks ((1)) and ((2)) act. Negative values reverse them | 100 % |
| **Freeze jack** | **Trigger toggles** switches on each signal. **Hold while high** freezes only while the signal is on | Trigger toggles |
| **Echo pattern** | **Dense** is thick. **Smooth** distorts more gently | Dense |
| **Chorus motion** | Slow movement inside the reverb | Subtle |
| **Keep the 2.0 sound** | For patches made with old test versions. Leave it off | Off |

## Good to know

- **shimmer and pitch do nothing.** You are in **clean** mode. Pick another with **mode** ((B)).
- **New notes get no reverb.** While **freeze** ((D)) is lit, new sound does not enter the reverb. Press it again.
- **The high octaves are piercing.** Turn **damp** ((F)) right or lower **shimmer** ((A)).
- **I want a long reverb, but it fades quickly.** A high **shimmer** makes the tail seem shorter. Lower it to around 20 % and raise **space** ((C)).
