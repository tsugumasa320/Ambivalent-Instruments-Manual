# Lowsn

Extreme distortion that crushes any sound into a buzz. Use it to roughen drums or thicken a synth bass. Adding more distortion doesn't make the volume leap up.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect (distortion) |
| Width | 4 HP |
| Polyphony | Up to 16 channels |

</div>

## Quick start

1. Patch a synth or drums into **in L** ((2)), and **out L / out R** ((3)) into your audio output (**Audio**). For a mono source, **in L** alone is enough.
2. **drive** ((A)) **starts at maximum**, so you hear heavy distortion right away.
3. Turn **drive** fully left. You are almost back to the original sound.
4. Turn it slowly from fully left to 20 (pointing straight left). You should hear the grit build up quickly. Beyond that, it is mainly the fading tails that get louder.
5. Turn **mix** ((B)) left to blend the original back in and regain definition.

</div>
</div>

!patch basic

## drive flattens the wave

<div markdown style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,8rem),1fr));gap:0 1rem">

!fig drive-in

!fig drive-0

!fig drive-20

!fig drive-100

</div>

A 5 V sine wave at different settings. Measured from the module.
{ .cap }

As you raise **drive**, the top and bottom of the wave are pressed flat. That is the buzz you hear. Above 20 the wave is nearly square. From there on, what changes most is the quiet parts, as shown next.

## Quiet sounds get louder too

!fig tail

Output for one short note that fades quickly. Measured from the module.
{ .cap }

The higher the **drive**, the louder the fading tails and the noise between sounds. On drums, every hit gets a long, powerful tail. If you want quiet gaps between hits, turn **drive** down.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **drive** | Amount of distortion. Even 0 rounds the sound very slightly | 0 – 100 (**100**) |
| ((B)) | **mix** | Balance between the original and the distorted sound. Fully left is the original only | 0 – 100 % (100 %) |
| ((C)) | **level** | Fine adjustment of the final volume. No change in the centre | −6 – +6 dB (0 dB) |
| ((D)) | **att** | How much the signal at the **drive** jack ((1)), just to its right, moves the **drive** knob. Right: same direction. Left: opposite. Centre: no effect. Ignore it if you don't use the jack | −10 – +10 /V (0) |

The two **peak** lights show the left and right output level.

## Settings to try

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot warm
<div markdown>

### Gentle warmth

Keeps the original and adds a little thickness and grit. For drums and bass.

!settings warm

</div>
</div>

<div class="recipe" markdown>
!shot fuzz
<div markdown>

### Fuzz

Thick and crushed, like a guitar fuzz pedal. For single-note synth bass and leads.

!settings fuzz

For more definition, turn **mix** to about 70 %.

</div>
</div>

<div class="recipe" markdown>
!shot halo
<div markdown>

### A long tail behind the beat

Puts a long, distorted tail behind the original. On a drum loop, the tails spread out like a wall.

!settings halo

If the tails are too much, lower **mix** first.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **drive** in | Moves the **drive** knob for you. With an LFO, the distortion slowly swells and falls. With **att** fully right, +1 V adds 10 |
| ((2)) | **in L / in R** | Audio. **in L** alone feeds both sides |
| ((3)) | **out L / out R** | Audio |

## Right-click menu

You can normally leave both on.

| Item | What it does |
|---|---|
| **Level compensation** (default: on) | Automatically lowers the volume that **drive** adds. With it off the output is **much louder**, so turn your volume down first |
| **Input DC blocker (5 Hz)** (default: on) | Removes any constant voltage from the input, which could choke the sound |

## Good to know

- **Turning drive hardly changes anything.** Above 20, a normal sound is already almost fully crushed. Listen between 0 and 20.
- **There is hiss or buzz between sounds.** Quiet noise is being lifted too. Lower **drive**, or clean the gaps with [Shuttr](../shuttr/index.md).
- **The drive jack does nothing.** **att** has no effect in the centre, and the **drive** knob can't go above 100. Turn the knob down and **att** to the right.
