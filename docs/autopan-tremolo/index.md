# AutoPanTremolo

Sweeps a sound from side to side, or pulses its volume. Use it to add width and rhythm to sounds that sit still.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect |
| Width | 8 HP |
| Speed | 0.01 – 50 Hz (once every 100 s to 50 times a second) |
| Polyphony | Up to 16 channels, all moving together |
| Tempo sync | Patch a clock into **clock** |

</div>

## Quick start

1. Patch a sustained sound into **inL** ((5)) and take **outL / outR** ((6)). Headphones make the movement easier to hear.
2. **The sound should travel from side to side once a second.**
3. Set the speed with **freq** ((D)) and the depth with **amount** ((E)).
4. Flip the switch ((B)) to **tremolo** and the sound stays in place while its volume pulses.

</div>
</div>

!patch basic

## Reading the screen

The lines on the screen ((C)) show how far apart the left and right movements are. Blue is left, orange is right.

- The two lines **lie on top of each other**: **phase** is 0° (default)
- The two lines **mirror each other**: **phase** is 180°

These lines are not the volume itself. The two bars at the bottom of the screen show the current left and right volume.

## Side to side, or both together?

Whether the sound travels or just pulses depends on two controls together: the switch ((B)) and **phase** ((G)). Normally, leave **phase** at its default of 0° and choose with the switch. At 180° the two positions swap roles.

| What you want | Switch ((B)) | **phase** ((G)) |
|---|---|---|
| Sound travels left and right (auto-pan) | **pan** | 0° |
| Only the volume pulses (tremolo) | **tremolo** | 0° |

This is how the volume coming out changes:

!fig modes

This figure shows volume. Higher means louder. Blue is left, orange is right. Measured.
{ .cap }

## Changing the movement

### wave

Turning from left to right passes through four shapes. Stop in between to get a mix of the two neighbours.

!fig wave

Higher means louder. The time below each shape is where the knob points. Measured.
{ .cap }

With random steps, left and right move independently, and turning **phase** makes no difference.

### shape

!fig shape

Turn right to flip quickly between loud and quiet, for a choppier pulse. Measured.
{ .cap }

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **wave** | Shape of the movement: smooth → straight → rise and drop → random steps | 0 – 3 (0) |
| ((B)) | **pan / tremolo** | Selects the type of movement. Works together with **phase** | (pan) |
| ((C)) | Screen | Shows the left and right movement and the current volume | |
| ((D)) | **freq** | Speed. Just past 9 o'&#99;lock is once a second, just past 11 o'&#99;lock 5 times | 0.01 – 50 Hz (1 Hz) |
| ((E)) | **amount** | Depth. 0 % means no effect | 0 – 100 % (100 %) |
| ((F)) | **shape** | Further right makes the changes more abrupt | 0 – 1 (0) |
| ((G)) | **phase** | Offset between left and right. The knob has no end stops and its angle does not show the value, so check the lines on the screen ((C)) or hover over it | 0 – 180° (0°) |

**Press and hold phase** for about half a second without moving it to flip the movement upside down. Use it to turn "rise and drop" into "drop and rise". Hold again to flip it back.

## Following the tempo

Patch a clock with one pulse per beat into **clock** ((1)). **freq** ((D)) then chooses how many beats one full cycle takes.

| **freq** points to | Length of one cycle |
|---|---|
| 7 to 10:30 | 16 beats |
| 11 to 12 o'&#99;lock | 8 beats |
| 1 o'&#99;lock | 4 beats |
| 2 o'&#99;lock | 2 beats |
| 3 o'&#99;lock | 1 beat |
| just before 4 o'&#99;lock | 1/2 beat |
| 4:30 | 1/4 beat |
| 5 o'&#99;lock | 1/8 beat |

Positions are approximate. Fine-tune by ear.

Only the speed follows the clock. The start of the movement does not line up with the beat.

If the clock stops, the movement carries on at the last speed. Unplug the cable to make **freq** set the speed in Hz again.

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot slowpan
<div markdown>

### Drifting pad

One trip from side to side and back takes 5 seconds. Adds width to long, sustained sounds.

!settings slowpan

</div>
</div>

<div class="recipe" markdown>
!shot trem
<div markdown>

### Classic tremolo

The volume shivers 5 times a second. Made for electric piano and guitar-like sounds.

!settings trem

Speeds of 4 to 7 Hz sound natural.

</div>
</div>

<div class="recipe" markdown>
!shot random
<div markdown>

### Flicker

Left and right jump to random volumes. Turns a plain drone into something that twinkles.

!settings random

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **clock** in | One pulse per beat. Patching it turns on tempo sync |
| ((2)) | **freq** in | +1 V makes it 2 Hz faster (up to ±5 V) |
| ((3)) | **amnt** in | +1 V adds 20 % (up to ±5 V) |
| ((4)) | **phase** in | −5 V is 0°, 0 V is 90°, +5 V is 180°. The knob has no effect while this is patched |
| ((5)) | **inL / inR** | Audio. If only one is patched, it feeds both sides |
| ((6)) | **outL / outR** | Audio |

## Right-click menu

| Item | What it does |
|---|---|
| **SSD1306 128x64 preview** / **Tint** | Cosmetic only: makes the screen look like a small hobby-electronics display (SSD1306). **Tint** sets its colour. Safe to ignore |
| **Freq Curve** | Response of the **freq** knob. Higher numbers give finer control over slow speeds (default 2.70) |
| **Wave Bottom Bar** | Shows the volume bars at the bottom of the screen (default on) |
| **Invert** | Flips the movement upside down, same as holding **phase** (default off) |

## Good to know

- **It is set to pan but nothing moves sideways.** **phase** ((G)) has moved away from 0°. Right-click it and type `0`. Patches made with an earlier version may open at 180°.
- **It became very slow when I patched a clock.** At its default position, **freq** means one cycle every 16 beats. Turn it to 3 o'&#99;lock for one cycle per beat.
- **The sound drops out.** At 100 % **amount** the quietest point is silence. Try 50 to 70 %.
