# Cheby

Adds higher tones (overtones), such as the octave above, to a simple sound, one slider at a time. Start with a plain sine wave and build organs, woodwinds and bell-like plucks.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect (tone building) |
| Width | 8 HP |
| Best input | A sine wave (an oscillator's **SIN** output) |
| Polyphony | Up to 16 channels, so chords stay clean |

</div>

## Quick start

At the defaults you **won't hear any effect**. Go in this order:

1. Patch the **SIN** output of an oscillator (a module that makes a raw tone, such as Rack's **VCO**) into **inL** ((1)), and **outL / outR** ((2)) into your audio output (**Audio**).
2. Move **drywet** ((B)) to the right end (100 %). It distorts a little on the way, but at the right end you are back to the original sound.
3. Move **H1** ((A)) to the left end. The sound goes silent for now. Then move **H2** ((A)) to the right end. The note should jump **one octave up**.
4. Set **H1** just short of the right end (−8 dB) and **H2** to about −10 dB. The two blend into one brighter tone.

</div>
</div>

!patch basic

## What H1 to H8 sound like

The number after **H** says how many times higher the tone is. H2 is twice as high, which is one octave up.

<div markdown style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr));gap:0 1rem">

!fig harmonics-low

!fig harmonics-high

</div>

A sine wave with one slider raised at a time. Grey is the input, gold the output. The small text shows the pitch you get if the original note is a C. Measured from the module.
{ .cap }

| Combination | Sounds like |
|---|---|
| **H1** – **H4**, each quieter than the last | A warm organ |
| **H1**, **H2**, **H4**, **H8** (octaves) | Clear and glassy |
| **H1**, **H3**, **H5**, **H7** (odd numbers) | Hollow, like a flute or clarinet |
| More **H5** – **H8** | Metallic and sharp |

## Louder in, brighter out

<div markdown style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10.5rem),1fr));gap:0 1rem">

!fig level-loud

!fig level-mid

!fig level-soft

</div>

The same settings (**H1**, **H3**, **H5** and **H7** raised) with sine waves of different loudness. Top: the waveform, drawn at equal height. The bars show how much of each tone, **H1** to **H8**, comes out. Measured from the module.
{ .cap }

Loud sounds come out bright, quiet ones mellow. If you change the volume **before** Cheby, each note starts bright and softens as it fades, like an acoustic instrument.

Other sounds work too. Sawtooth waves, chords and drums turn gritty and distorted rather than gaining clean overtones.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **H1** – **H8** | Amount of each overtone. Silent at the left end. The centre is already very quiet (−30 dB), so mostly use the right half | −∞ – 0 dB (**H1** 0 dB, others −∞) |
| ((B)) | **drywet** | Balance between the original and the new tone. The left end is the original only | 0 – 100 % (0 %) |

## Settings to try

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot organ
<div markdown>

### Organ

For a sine wave. Each higher overtone is a little quieter, for a warm, simple tone.

!settings organ

For more brightness, raise **H8** to −20 dB and lower **H1** to −10 dB.

</div>
</div>

<div class="recipe" markdown>
!shot reed
<div markdown>

### Woodwind

For a sine wave. Only odd overtones, for a hollow, slightly nasal tone. Good for melodies.

!settings reed

</div>
</div>

<div class="recipe" markdown>
!shot pluck
<div markdown>

### Bright pluck

Shape the volume before Cheby, as in the diagram below. Notes start bright and turn mellow as they fade.

!settings pluck

</div>
</div>
</div>

!patch pluck

How to patch the bright pluck. The keyboard's **GATE** starts the envelope, and the VCA raises and lowers the volume on every note. Cheby comes after the VCA.
{ .cap }

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **inL / inR** | Audio. If only one is patched, it feeds both sides |
| ((2)) | **outL / outR** | Audio |

## Right-click menu

| Item | What it does |
|---|---|
| **Soft Clip Outputs** (default: off) | Makes overloads sound softer. Quiet sounds get up to about three times louder |

## Good to know

- **Nothing changes.** Either **drywet** is at 0 %, or only **H1** is up. **H1** is the original note, so raise **H2** or higher.
- **It distorts.** The sliders add up. When you use two or more, keep each at −6 to −12 dB. With **drywet** in the middle, the original is added on top, which also makes it louder.
- **It hardly differs from the input.** The input is too quiet. Patch the oscillator straight in, at full level.
- **I hear a thump when notes start or end.** When the level changes suddenly, **H2**, **H4**, **H6** and **H8** briefly push the output to one side. Use only odd sliders, or add a filter that removes lows (high-pass) after Cheby.
