# Forbidden Boids

A flock of birds flies across the screen, and **you hear only the pitches where the birds are**. Bunched up, they whistle; spread out, they sound like wind. You can also feed in your own sound and let the birds carve it.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Sound source, effect |
| Width | 14 HP |
| Pitch range | 40 Hz – 12 kHz |
| Polyphony | Up to 16 channels of input |

</div>

## Quick start

1. Patch **out L / out R** ((10)) to your audio output. That is enough to hear a soft, shifting rush of noise.
2. Turn **flock** ((E)) fully left. Within a few seconds the birds gather and **you should hear a breathy whistle.**
3. Drag the gold ring on the screen ((A)) from side to side. **Left is lower, right is higher.**
4. Turn **flock** fully right. The birds fill the sky and the whistle turns into wind.

</div>
</div>

!patch basic

Leave the inputs empty. You hear the built-in noise.
{ .cap }

## Reading the screen

!fig screen

Enlarged view of the screen.
{ .cap }

- Pitch runs **across** the screen: birds on the left play low sounds, birds on the right play high ones.
- **Up and down** is loudness, not pitch: the higher a bird flies, the louder its sound.
- Where there are no birds, there is no sound.

Press anywhere on the screen and the gold ring jumps there, with the flock following. Moving it sideways is the same as turning **where** ((B)); moving it up and down is **height** ((C)).

## From whistle to wind with flock

!fig flock

The pitches that sound at three settings of **flock**. You hear only the gold parts. Measured.
{ .cap }

Start with **flock** ((E)). This one knob sets most of the character.

## Stacking sounds with hold

!fig hold

The sound as **where** is turned up. Left to right is time, bottom to top is pitch. Measured.
{ .cap }

Press **hold** ((H)) so that it lights, and every pitch the birds pass keeps sounding, getting thicker and thicker. Press it again and the held sound goes away. It is easiest to hear with **flock** fully left while you move the ring a long way.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | Screen | The flock and what is sounding now. Drag to call the birds | |
| ((B)) | **where** | The pitch the flock gathers around. Further right is higher | 40 Hz – 12 kHz (about 920 Hz) |
| ((C)) | **height** | How high the flock flies. Further right is higher up and louder | 0 – 100 % (60 %) |
| ((D)) | **level** | Output volume. Turned up too far, the sound distorts | Silent – +13 dB (0 dB) |
| ((E)) | **flock** | Left bunches the birds up, right scatters them | 0 – 100 % (40 %) |
| ((F)) | **birds** | Number of birds. Fewer leaves gaps in the sound, more fills them in. The volume stays about the same | 1 – 250 (100) |
| ((G)) | **speed** | How fast they fly. Fully left, they freeze in place. Just after a **reset**, they first take about 8 seconds to gather, then freeze | 0x – about 8x (1x) |
| ((H)) | **hold** button | While lit, keeps the sound of every place the birds pass | Off |

Use **level** to set the volume. **height** is there for playing with the sound.

The places of the birds and the sound kept by **hold** are saved with your patch, so it sounds the same when you open it again.

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot whistle
<div markdown>

### Whistle

A small, tight flock that sounds like a breathy whistle.

!settings whistle

Next, patch a slow LFO into **where** ((2)) and the pitch swims up and down.

</div>
</div>

<div class="recipe" markdown>
!shot wind
<div markdown>

### Distant wind

A wide flock drifting slowly, with **level** turned down to sit quietly behind a track.

!settings wind

For a stronger wind, turn **speed**, **where** and **level** right.

</div>
</div>

<div class="recipe" markdown>
!shot chord
<div markdown>

### Frozen chord

Just 8 birds, stopped in mid-air. Their different pitches stack up like a chord.

!settings chord

For a different chord, double-click **speed** to put it back to its default, let the birds fly for a few seconds, then turn it fully left again. While they are frozen, turning **where** or **flock** changes nothing. Patch a clock into **reset** ((8)) to change the chord on every beat.

</div>
</div>
</div>

## Carving a sound

!patch carve

Patch a sound into **in L** ((7)) and it replaces the built-in noise. You hear only the parts of it where the birds are.
{ .cap }

1. Patch a sound with both lows and highs, such as drums or a pad (a long, soft chord), into **in L**.
2. Turn **flock** ((E)) left to about 9 o'clock. Only part of the sound is left.
3. Patch a slow LFO into **where** ((2)). **The part you hear should travel between low and high.**

The result comes out about 0.04 s later than the original, so the two can sound out of step if you play them together.

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **flock** in | +1 V adds 10 % |
| ((2)) | **where** in | +1 V adds 10 %, about 0.8 octave up. It is not V/Oct, so a keyboard will not play in tune |
| ((3)) | **height** in | +1 V adds 10 % |
| ((4)) | **level** in | +1 V adds 10 % |
| ((5)) | **birds** in | +1 V adds 25 birds |
| ((6)) | **speed** in | +1 V moves the knob by 10 % |
| ((7)) | **in L / in R** | Audio inputs. Either one alone feeds both sides |
| ((8)) | **reset** in | A trigger scatters the flock across the sky and clears what **hold** has kept |
| ((9)) | **hold** in | While a gate is on, works as if the **hold** button were lit |
| ((10)) | **out L / out R** | Audio outputs |

The CV at ((1)) to ((6)) is added to the knob. Negative voltage lowers it.

## Right-click menu

| Item | What it does | Default |
|---|---|---|
| **Built-in sound** | The sound inside. **White noise** is a bright hiss, **Pink noise** is softer, **None** is silent | Pink noise |
| **Stereo** | Left and right. **Flight** moves the sound the way the birds fly; **Echo** makes the right side follow a moment later; **Mono** plays the same on both sides | Flight |
| **Scatter the flock now** | Scatters the birds across the sky, like the **reset** jack | |
| **Fine tuning** | 12 sliders for how each bird behaves. You can ignore them. **Reset fine tuning** puts them back | |
| **Engine** | How the sound is made. **Classic** is quiet and does not behave as described here. Stay on **Flock** | Flock |

## Good to know

- **Moving where or the ring changes nothing.** With **speed** ((G)) fully left the birds cannot move. Turn it up a little.
- **I can't hear the sound I patched into in L.** There are no birds at its pitch. Turn **flock** right, or move the ring sideways to find it.
- **With hold lit, the same noise goes on whatever the birds do.** Everything the birds passed is still sounding. Turn **hold** off, or use **reset** ((8)) to start again. After a reset, it starts keeping sounds once the birds have gathered: about 2 seconds, or up to about 8 with **speed** turned down.
- **The volume wanders when only one output is patched.** The default, **Flight**, shifts the sound left and right as the birds turn. Right-click and set **Stereo** to **Mono**.
