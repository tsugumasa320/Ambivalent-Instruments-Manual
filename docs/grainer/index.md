# Grainer

An effect that chops the last 6 seconds of sound into tiny pieces and layers them back together. Short notes turn into wide, cloud-like textures.
{ .lead }

<!-- 引き出し線の先につながらない余分な点を隠す（grainer.yml の at を参照） -->
<style>.panel .mk:is([data-k=A],[data-k=B],[data-k=J],[data-k=K],[data-k=N]) .dt:nth-of-type(2) { display: none }</style>

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect (granular) |
| Width | 12 HP |
| Recording length | The last 6 seconds, always running |
| Chords | Mixed together and processed as one sound |

</div>

## Quick start

1. Patch a synth or other sound into **inL** ((7)) and listen to **outL / outR** ((10)).
2. Turn **wet** ((N)) fully right, so you hear only what Grainer makes.
3. Play a melody for a few seconds. **You should hear it come back as a blur, with recent and slightly older notes overlapping.**
4. While you are still playing, press **freeze!** ((G)). The blue light comes on and **the sound keeps going even after you stop.** Press again to return.

</div>
</div>

!patch basic

If your synth has separate L and R outputs, patch R into **inR** too. If it has only one, **inL** alone is enough, as shown.
{ .cap }

## How it works: layers of tiny pieces

Grainer is always recording what comes in. It keeps taking short pieces from that recording and plays them on top of each other. Each piece is called a **grain**.

!fig grains

A sketch of the idea. The coloured parts are the pieces being cut out.
{ .cap }

**freeze!** stops the recording. Grains keep coming from the same 6 seconds, so the sound never runs out.

## Start with these four

There are many controls, but these are enough to begin with. Leave the rest at their defaults and explore them later.

| Control | What happens |
|---|---|
| **size** ((I)) | Length of each grain. Lower is fluttery; higher is smooth and closer to the original |
| **dens** ((J)) | How many grains you get. Lower breaks up into separate blips; higher builds a thick cloud |
| **pitch** ((C)) | How high the grains sound. The **x2** mark is one octave up; between the **2/3** and **1/3** marks is one octave down |
| **freeze!** ((G)) | Stops recording and holds the current sound |

!fig sizedens

Measured output with one steady note going in. In the left column, where **dens** is low, each bump is roughly one grain.
{ .cap }

## Reading the screen

The screen ((H)) shows the 6 seconds of recording and the grains being played. The recording moves from right to left.

!fig screen

An enlarged example of the screen.
{ .cap }

**position** ((B)) sets where in the recording grains are taken from. Fully right is "now" and 12 o'clock is 3 seconds ago. Turning up **rand ⇄** ((F)) scatters them from there **to the left, into the past**.

**To hear only older sound**, turn the knobs in this order.

1. Turn **rand ⇄** almost fully left. At its default it spreads grains over about 3 seconds, so narrow it first.
2. Turn **position** to the left. Fully left is the oldest sound still kept, about 6 seconds ago.

If you leave **rand ⇄** at its default and turn **position** left of 12 o'clock, the scatter narrows so it stops at the left edge. New sound never mixes in.

## Keep it in tune with quant

**quant** ((L)) pulls each grain to the nearest of a few fixed pitches. Only pitches that sit well with the original remain, so you can move **pitch** and **rand ⇅** a long way and still sound musical.

!fig quant

Dots are the pitches a grain can take. Gold marks the ones that blend best, such as octaves. At 0.0, any pitch is possible.
{ .cap }

It starts at the top, **1.0**, the safest setting. If you change it, stop at one of these:

- the white centre line (0.5)
- the **.75**, **.66**, **.33** or **.25** mark
- the very bottom (**0.0**)

x1, the original pitch, is always one of the choices. Off the marks, though, the other grains **tend to clash with it**. If the yellow light on the slider handle blinks, you are off the marks. To set it exactly, right-click the slider and type a number such as 0.33.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **window** | Shape of each grain. Left starts sharply, like a pluck; right swells and cuts off. Grains sound shorter near either end | −1 – 1 (0) |
| ((B)) | **position** | Where in the recording grains are taken from. Further right is newer | 0 – 100 % (100 %) |
| ((C)) | **pitch** | Pitch of the grains. Higher also makes them shorter. With **quant** at 1.0 it snaps to x1/3, x1/2, x1, x2 or x3, even between marks. The **2/3** mark is the border between x1 and x1/2 | x1/3 – x3 (x1) |
| ((D)) | **rev** | Plays the grains backwards. The green light comes on and the dots on the screen turn green | (off) |
| ((E)) | **rand ⇅** | Gives each grain a different pitch. The number is octaves up and down | 0 – 3 (0.5) |
| ((F)) | **rand ⇄** | Scatters where grains are taken from. The centre reaches about 3 seconds back; going further right changes little | 0 – 1 (0.5) |
| ((G)) | **freeze!** | Stops the recording. The blue light comes on | (off) |
| ((H)) | Screen | Shows the recording and the grains. Moving **window**, **pitch** or **quant** briefly shows its shape or value | |
| ((I)) | **size** | Length of each grain. 0.05 – 1 second at x1 | 0 – 100 % (50 %) |
| ((J)) | **dens** | How many grains play. At the bottom there are none | 0 – 100 % (50 %) |
| ((K)) | **stereo** | How far grains spread left and right. At the bottom they stay in the centre | 0 – 1 (0.5) |
| ((L)) | **quant** | Spacing of the pitches that grains snap to | 0 – 1 (1) |
| ((M)) | **in gain** | Input level, including the original sound. 1 leaves it unchanged | 0 – 2 (1) |
| ((N)) | **wet** | Mix of original and grains. Fully left is original only, fully right is grains only | 0 – 1 (0.5) |
| ((O)) | **reverb** | Adds a sense of space to the grains | 0 – 1 (0) |

## Settings to try

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot frozen
<div markdown>

### Frozen chord

One chord becomes an endless background.

1. With **freeze!** off, set the values below.
2. Hold a chord for about 6 seconds.
3. Press **freeze!** while it is still sounding. The chord keeps going after you let go.

!settings frozen

You won't hear what you play into it after that, so add another instrument on top. Move **position** and **pitch** slowly to change its character.

</div>
</div>

<div class="recipe" markdown>
!shot octaves
<div markdown>

### Octave mist

Grains fall around one octave above the original. Try it on slow melodies or guitar.

!settings octaves

If it gets too bright, turn **pitch** back to the centre (x1).

</div>
</div>

<div class="recipe" markdown>
!shot stutter
<div markdown>

### Stutter

Short grains scatter left and right, close behind the original. For voice and drums.

!settings stutter

Set the number of grains with **dens** and how choppy they are with **size**.

</div>
</div>
</div>

## Jacks

For every CV input except **pitch**, +1 V equals moving the knob or slider by 20 % of its travel.

| | Jack | Signal |
|---|---|---|
| ((1)) | **pitch** in | V/Oct: +1 V raises the pitch by one octave. Together with the knob, the range is x1/3 to x3. To play it from a keyboard, set **quant** to 0.0 |
| ((2)) | **window** in | Same as the knob |
| ((3)) | **pos** in | Same as **position** |
| ((4)) | **size** in | Same as the slider |
| ((5)) | **dens** in | Same as the slider |
| ((6)) | **stereo** in | Same as the slider |
| ((7)) | **inL / inR** | Audio. Grains are made from left and right mixed together |
| ((8)) | **wet** in | Same as the knob |
| ((9)) | **rbv** in | Same as **reverb** |
| ((10)) | **outL / outR** | Audio |

## Right-click menu

You can leave all of these alone at first.

| Item | What it does (default) |
|---|---|
| **Soft clip** | Rounds off peaks that are too loud (off) |
| **Pitch knob** | **Repitch** also bends grains that are already playing. **Per-grain** changes only the ones that start next (Repitch) |
| **Wet gain** | Volume of the grains. +16 dB is about as loud as the original. Five steps from 0 to +20 dB (+16 dB) |
| **Reverb on** | What **reverb** is added to. **Dry** is the original, **Wet** the grains, **Mix** everything (Wet) |
| **Grain Voices** | The most grains that can play at once, 4 – 128. More is thicker but uses more CPU (32) |
| **SSD1306 preview** | Turn on **Enable** to make the screen look like a small hardware display. The sound doesn't change (off) |

Patches saved with an earlier version open with **Wet gain** at 0 dB, so their volume stays the same.

## Good to know

- **I can't hear much of an effect.** Turn **wet** ((N)) fully right to remove the original sound.
- **I pressed freeze! and it went silent.** There was no sound in the recording at that moment. Press it again to release, then press it while you are playing. A frozen recording is saved with your patch.
- **rand ⇅ does nothing.** With **quant** at 1.0, small differences snap back to the original pitch. Turn it to about 10 o'clock and grains an octave up or down start to appear.
- **The pitch is off when I play Grainer from a keyboard.** Set **quant** ((L)) to the bottom and **rand ⇅** ((E)) fully left. To play it like an instrument, feed in one steady note, press **freeze!**, then patch the keyboard's V/Oct into the **pitch** input ((1)).
