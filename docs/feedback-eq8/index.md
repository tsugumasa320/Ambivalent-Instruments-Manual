# Feedback EQ8

An equalizer that sends its output back into its own input. The ranges you raise ring on, and with more **feedback** they never stop, like a microphone too close to a speaker.
{ .lead }

!!! warning "Turn your volume down first"
    When the sound no longer stops, the output can suddenly get about twice as loud as usual (up to ±10 V). Put a module that can lower the volume (a VCA or mixer) between this one and your audio output, and start quietly.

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

1. Patch a short sound such as drums into **inL** ((1)), and **outL / outR** ((2)) through a VCA or mixer to your audio output (**Audio**), with the volume down. At the defaults, **nothing changes yet**.
2. Raise **170Hz** ((A)) halfway between the centre and the right end (+6 dB).
3. Right-click **feedback** ((B)), type `47` and press Enter. Each hit should gain a short, booming ring. At `50` the ring gets longer.
4. At `55` it never stops. Double-click **feedback** to centre it and silence the sound.

</div>
</div>

!patch basic

## How it works: the sound goes around again

!fig flow

**feedback** sets how much of the output returns to the input. The same sound passes through the sliders again and again, so **only the ranges you raised** keep growing. The sliders choose what rings, **feedback** chooses how much.

!fig ringing

Output for one click, with **170Hz** at +6 dB. The numbers on the left are **feedback**. Measured from the module.
{ .cap }

You only get a long ring in a **very narrow range**, just below the point where the sound never stops. To hit it, right-click and type a number, or hold Ctrl (Cmd on Mac) while dragging slowly. For a higher ring, raise **310Hz** instead of **170Hz**.

The higher you raise a slider, the less **feedback** it takes. A rough guide with one slider raised:

| Slider (**170Hz** – **1kHz**) | **feedback** where it never stops |
|---|---|
| +3 dB | about 70 % |
| +6 dB | about 50 % |
| +12 dB | about 25 % |

**60Hz**, and **3kHz** and up, need a little more. **12kHz** on its own never keeps ringing.

### feedback: right or left?

!fig sides

Change in loudness from **feedback** alone, with all eight sliders centred. Measured from the module.
{ .cap }

Go **right** to make it ring. To the left, the returning sound partly cancels the original, so it gets thinner and quieter. To begin with, right is all you need.

### EQ8 or Feedback EQ8?

| You want to | Use |
|---|---|
| Tidy up a sound, remove mud | [EQ8](../eq8/index.md) |
| Add ringing, make sounds that never stop | **Feedback EQ8** |

With **feedback** centred, the sliders work exactly as on EQ8.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **12kHz** – **60Hz** | Right is louder, left quieter. Raised ranges ring | −12 – +12 dB (0 dB) |
| ((B)) | **feedback** | How much sound goes back in. Centre is 0. The panel's −1 and 1 mean −95 % and +95 %. Hover to see the current value. The light shows the output level | −95 – +95 % (0 %) |

## Settings to try

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot drone
<div markdown>

### Endless drone

Send in one short sound and a tone near 310 Hz keeps going. Fade it in and out with the VCA or mixer after it.

!settings drone

Nudge the other sliders to change its colour. To stop it, centre **feedback**.

</div>
</div>

<div class="recipe" markdown>
!shot thin
<div markdown>

### Thin and dry

**feedback** used to the left. The sound still stops normally, and the lows step back. Good on synth layers that have become muddy.

!settings thin

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **inL / inR** | Audio. If only one is patched, it feeds both sides |
| ((2)) | **outL / outR** | Audio. Can get loud |

## Right-click menu

| Item | What it does |
|---|---|
| **Reset All** | Centres all eight sliders and **feedback**. Handy when things get out of hand |

## Good to know

- **It won't stop.** Double-click **feedback** to centre it. Stopping the input is not enough.
- **It won't ring.** Raise one slider to +6 dB or more and move **feedback** right. It also needs a sound to start it, and stays silent with nothing patched in.
- **One small move and it never stops.** Right-click and type a number instead. Lowering the slider to about +3 dB also helps.
- **The sound is oddly quiet or distorted.** With **feedback** far to the left, a raised **12kHz** can create a tone too high to hear. Keep **12kHz** at or below the centre.
