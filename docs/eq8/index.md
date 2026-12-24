# EQ8

An equalizer (EQ) that splits sound into eight ranges, from low to high, and lets you turn each one up or down. Use it to clear up a muddy sound, fatten a kick, or finish a mix.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect |
| Width | 8 HP |
| Ranges | Eight fixed points, 60 Hz – 12 kHz |
| Polyphony | Up to 16 channels |

</div>

## Quick start

1. Patch drums or a synth into **inL** ((1)), and **outL / outR** ((2)) into your audio output (**Audio**). For a mono source, **inL** alone is enough.
2. Every slider starts in the centre (0), so **nothing changes yet**.
3. Turn your volume down a little, then drag **3kHz** ((A)) slowly all the way right (**+12**). The sound should jump forward and turn slightly harsh. All the way left, it becomes distant and dull.
4. Double-click the slider to centre it again, then try the others the same way.

</div>
</div>

!patch basic

## Which slider do I move?

Sliders near the top work on high sounds, sliders near the bottom on low sounds.

!fig map

A rough guide. Brown is the body of the sound, blue is the start of each note (attack) and its clarity. For a fatter kick, move **60Hz** right; for a clearer one, **3kHz**.
{ .cap }

| Slider | Right (louder) | Left (quieter) |
|---|---|---|
| **12kHz** | Sparkle | Calmer top |
| **6kHz** | Crisper | Less hiss and sizzle |
| **3kHz** | Clear and up front. Too much hurts | Moves back |
| **1kHz** | Like a telephone | Less nasal |
| **600Hz** | Boxy | Cleaner |
| **310Hz** | Thicker. Too much sounds muddy | Clears up mud |
| **170Hz** | Fuller and warmer | Lighter |
| **60Hz** | Deep thump | Removes weight |

Not sure where to begin? **Turn down what you don't want** first. It sounds more natural than turning things up.

### How far one slider reaches

dB measures loudness: +6 dB doubles the signal, −6 dB halves it.

To tidy up a sound, 2 to 4 dB is usually enough. All the way right (+12 dB) makes that range about four times as big.

!fig shapes

The change in loudness with a single slider at +6 dB. Grey: **1kHz** at −6 dB. Measured from the module.
{ .cap }

The two outer sliders affect everything below or above them. The six in between only affect the area around them.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **12kHz** – **60Hz** | Right makes that range louder, left quieter. The light shows how strongly the range is sounding now | −12 – +12 dB (0 dB) |
| ((B)) | **gain** | Overall volume. The left side is steep: halfway to the end is already near silence | −70 – +6 dB (0 dB) |

## Settings to try

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot clear
<div markdown>

### Clear the mud

Cleans up a blurry synth or a whole mix. Still muddy? Move **310Hz** a little further left.

!settings clear

</div>
</div>

<div class="recipe" markdown>
!shot kick
<div markdown>

### Fatter kick

Adds weight and attack, and reduces the muddy part in between. **gain** is turned down because the boosts make everything louder.

!settings kick

</div>
</div>

<div class="recipe" markdown>
!shot phone
<div markdown>

### Telephone voice

Cuts the lows and highs hard and brings the middle forward. Good for breakdowns on vocals or drums, and the easiest way to hear what an EQ does.

!settings phone

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **inL / inR** | Audio. If only one is patched, it feeds both sides |
| ((2)) | **outL / outR** | Audio |

## Right-click menu

Common shapes in one click. You can still adjust the sliders afterwards.

<div markdown style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr));gap:0 1rem">

!fig preset-smile

!fig preset-bass

!fig preset-presence

!fig preset-vocal

</div>

Low sounds are on the left, high sounds on the right. Above 0 dB a range gets louder, below it quieter. Measured from the module.
{ .cap }

| Item | Use it for |
|---|---|
| **Reset All Bands**, **Flat Response** | Centre all eight sliders (both do the same; **gain** stays) |
| **Smile Curve** | An exciting sound with more lows and highs |
| **Bass Boost** | Thicker low end |
| **Presence Boost** | Bringing a buried sound forward |
| **Vocal EQ** | Bringing out the centre of a voice |
| **Soft Clip Outputs** (default: off) | Rounds off peaks that are too loud. Everything gets a little louder and slightly distorted |

## Good to know

- **It distorts.** Boosting makes everything louder. Move **gain** slightly left.
- **60Hz seems to do nothing.** Laptop and phone speakers can hardly play sounds that low. Check on headphones.
- **I want something wilder.** On [Feedback EQ8](../feedback-eq8/index.md), the ranges you raise ring on, or never stop.
