# Codec Decay

Makes a clean sound like the audio of an over-compressed video, or a phone call that keeps dropping. The further you turn the big **loss** knob, the more watery and broken it gets.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect |
| Width | 8 HP |
| Characters | codec / ghost / blur |
| Delay added | about 0.03 s, usually too short to notice (adjustable in the right-click menu) |
| Polyphony | Up to 16 voices, each processed on its own |

</div>

## Quick start

At its default of 60 %, **loss** can be too subtle to notice. Start by turning it up a lot.

1. Patch a synth or drums into **in L / in R** ((9)), and **out L / out R** ((10)) to your audio output. Bright, noisy sounds such as cymbals show the effect best. No source yet? Use **Gurgling** from [Getting started](../guide.md) with its knobs back at their defaults, for a rough sound.
2. Turn **loss** ((A)) right to about 4 o'clock (90 %). **The top end should disappear and the sound should turn muffled and watery.**
3. Turn **loss** fully left to get the original sound back. Go back and forth to compare.
4. Set **loss** back to 1 o'clock and turn **dropout** ((C)) right to 1 o'clock. The sound now cuts out from time to time, like a bad phone connection.

</div>
</div>

!patch basic

For a mono sound, patch **in L** only.
{ .cap }

## loss: how much is thrown away

Compressed audio files save space by throwing away the parts your ear is least likely to miss. **loss** sets how much goes.

!fig loss

One noise hit after passing through. Measured.
{ .cap }

Even 100 % is not silent: a thin remnant of the strongest sound remains. The volume stays about the same as parts disappear.

**tone** ((E)) chooses what goes first. Left loses the highs first and sounds muffled; right loses the lows first and sounds thin.

## Three characters

The switch to the left of **dropout** ((B)) sets how the sound breaks.

!fig characters

Measured. Compare the top edge of the right-hand column: the high sounds missing from **codec** are the strongest part of **ghost**.
{ .cap }

| Character | What you hear | Turning **loss** up |
|---|---|---|
| **codec** | An over-compressed video: watery and muffled | Leaves less and less of the sound |
| **ghost** | Only what **codec** throws away: thin and breathy, like a shadow | Throws away more, so more of the original appears. Makes sound even at 0 % |
| **blur** | Same notes, melted outlines. The start of each hit goes soft | Smears more |

Not sure? Start with **codec**. **ghost** works as an airy layer, and **blur** softens hard sounds.

## dropout: cuts and stutters

At the centre (12 o'clock), **dropout** ((C)) does nothing. The further you turn it either way, the more often it happens. Start with a small move from the centre: fully right is complete silence, and fully left never stops stuttering.

!fig dropout

**dropout** turned about 40 % to each side. Measured.
{ .cap }

While it happens, the blue dots on the left (stutter) or the red dots on the right (cut) light up. **time** ((F)) sets how long each one lasts: further left is longer.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **loss** | How much the sound breaks down | 0 – 100 % (60 %) |
| ((B)) | **blur / ghost / codec** | How it breaks down | 3 characters (codec) |
| ((C)) | **dropout** | Left makes the sound stutter, right makes it cut out. Off in the centre, silent when fully right | Stutter 100 % – Mute 100 % (off) |
| ((D)) | **freeze** | Holds the current sound. Press again to release | (off) |
| ((E)) | **tone** | Left loses highs first, right loses lows first | Dark 100 % – Bright 100 % (centre) |
| ((F)) | **time** | How fast the damage changes, and how long each dropout lasts. Left is slow and smeared, right is fast and gritty | 0 – 100 %, about 128 – 12 ms (50 %, about 35 ms) |
| ((G)) | **tail** | Up to 12 o'clock it adds a wash of reverb. Past 12 o'clock the output is broken down again and again, and the tail gets longer. Fully right, a short hit rings for about 1.5 s | 0 – 100 % (0 %). The display shows the reverb as smear and the repeated breakdown as re-encode |
| ((H)) | **mix** | Balance of original and broken sound. Fully right is only the broken sound | 0 – 100 % (100 %) |

### Holding a sound with freeze

Press **freeze** ((D)) while something is sounding. If you press it in silence, it glows dimly, waits for the next sound, catches it and lights up fully.

**To hold a sound forever, turn time fully left.** The further right **time** is, the faster the held sound is replaced by whatever is coming in. If nothing is coming in, it fades away.

In **ghost**, the volume depends a lot on the moment you press. If it is too quiet, release and press again.

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot call
<div markdown>

### Bad connection

A muffled voice that keeps cutting out. For vocals and melodies.

!settings call

Too many gaps? Move **dropout** closer to the centre.

</div>
</div>

<div class="recipe" markdown>
!shot ghost
<div markdown>

### Ghost layer

Only the discarded sound, floating in a light wash. For synth chords and drums.

!settings ghost

To layer it under the original, set **mix** to around 10 o'clock.

</div>
</div>

<div class="recipe" markdown>
!shot glitch
<div markdown>

### Sticking beat

Moments get stuck, as if the machine had frozen. For drums and busy phrases.

!settings glitch

Turn **time** right for shorter, finer stutters.

</div>
</div>
</div>

## Jacks

Jacks ((1)) to ((6)) add to the knob position. For all of them, +1 V equals turning the knob right by 10 % of its range.

| | Jack | Signal |
|---|---|---|
| ((1)) | **tone** in | With the knob centred, −5 V is fully left and +5 V fully right |
| ((2)) | **time** in | 0 – 10 V covers the full range |
| ((3)) | **tail** in | 0 – 10 V covers the full range |
| ((4)) | **mix** in | 0 – 10 V covers the full range. Turn the knob down first |
| ((5)) | **loss** in | 0 – 10 V covers the full range |
| ((6)) | **dropout** in | With the knob centred, −5 V is full stutter and +5 V is complete silence |
| ((7)) | **freeze** in | Holds the sound while a gate signal is on |
| ((8)) | **drop** out | 10 V while the sound stutters or cuts out. Use it to play another sound in the gaps |
| ((9)) | **in L / in R** | Audio. **in L** alone feeds both sides |
| ((10)) | **out L / out R** | Audio |

## Right-click menu

| Item | What it does | Default |
|---|---|---|
| **Focus** | Keeps only one range of pitch. Higher values are narrower, like a telephone. **tone** moves the range (1.5 kHz at the centre) | Off |
| **Focus band** | **Keep** leaves that range. **Cut** removes it | Keep the band |
| **Keep the volume steady as loss rises** | Makes up for the volume lost as parts disappear. When off, **ghost** can be very quiet | On |
| **Dropout stereo spread** | Lets cuts and stutters happen separately on the left and right | Off |
| **Frame size** | **Coarse** is grittier and halves the added delay. **Fine** is smoother and doubles it | Normal |
| **Delay the dry signal to match** | Delays the original sound in **mix** by the same amount so the two line up | On |
| **Version 2.1 sound** | For patches made with old test versions. Leave it off | Off |

**Now**, at the bottom, shows the current added delay and how much of the sound is left.

## Good to know

- **I can't hear the effect.** On simple sounds, **loss** at 60 % changes very little. Go above 80 %, or try bright material such as drums.
- **It sounds slightly late.** Processing adds about 0.03 s (27 – 29 ms). Set **Frame size** to **Coarse** to halve it.
- **A frozen sound fades away.** Turn **time** ((F)) fully left.
- **There is no sound at all.** With **dropout** ((C)) fully right, the sound stays cut. Turn it back to the centre.
