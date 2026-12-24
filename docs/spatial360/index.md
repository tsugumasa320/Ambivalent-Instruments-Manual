# Spatial 360

Places a sound anywhere around your head, and circles it. **Listen on headphones or earphones.** On speakers you will hardly notice front from back.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect (mono input) |
| Width | 6 HP |
| You need | Headphones or earphones |
| Polyphony | Up to 16 channels, each can have its own position |

</div>

## Quick start

1. **Put on headphones**, with left and right the correct way round.
2. Patch a sound into **in** ((4)) and take **L / R** ((5)) to your audio output. If your source has two outputs, L and R, use L only. With the defaults it comes from the front right. A clear, bright sound such as drums works best. No source yet? Use **out L** of **Gurgling** from [Getting started](../guide.md).
3. On the screen ((A)), drag the gold ball to the far left. **The sound should move to your left.**
4. Turn **spin** ((B)) a little right of centre, to about half past one. **The sound starts to circle your head.** Double-click the knob to stop it where it is.

</div>
</div>

!patch basic

Always patch both **L** and **R**. With only one of them you cannot hear where the sound is.
{ .cap }

## Placing the sound

!fig place

Enlarged view of the screen.
{ .cap }

- Press anywhere on the screen and the ball jumps there. Keep dragging to move it.
- Drag past the ring and the ball stops at the edge. Drag back and it follows at once.
- In the middle of the head, the sound plays normally with no position.
- **Straight ahead, the ball is hidden behind the head.** The sound is still there. If a thin outline glows on both sides of the body, the sound is in front.
- Double-click to return to the starting place, front right.
- You can grab the ball while **spin** is turning it. It carries on from where you let go.

## Hearing it turn

!fig turn

Loudness at each ear as a hiss makes one clockwise turn from the front. Measured.
{ .cap }

A sound on the right is louder in your right ear, and a sound on the left is louder in your left. The other ear hears it quieter, duller and a tiny moment later, as it would with a real head.

When the sound is **straight ahead or straight behind**, both ears hear it equally loud. What changes is the tone: a sound behind you is duller. Bright sounds such as cymbals also get quieter. How clearly you hear this varies from person to person, and movement makes it easier.

## Distance and room

!fig space

The same short hit in four settings. Left to right is time, height is loudness. Enlarged to show the echoes, so the start of rows 1 and 3 is cut off by the frame. Measured.
{ .cap }

**distance** ((C)) alone just gives a quiet, dull sound. Add **room** ((D)) as well and it seems far away.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | Screen | Drag the gold ball to place the sound. The ball always shows where the sound is now | Around the head (52° right, front) |
| ((B)) | **spin** | Circles the sound. Right is clockwise, left is anticlockwise; farther from the centre is faster | Either way: one turn in 50 s – 4 turns per second (centre = stopped) |
| ((C)) | **distance** | How far away. Further right is quieter and duller | 0 – 100 % (0 %) |
| ((D)) | **room** | Echo of a room. Further right is a larger hall with a longer echo. Turn it fully left and the echo stops almost at once | 0 – 100 % (0 %) |
| ((E)) | **drift** | Lets the sound wander slowly and irregularly. Further right wanders more and moves a little farther away | 0 – 100 % (0 %) |

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default. Where a card lists **ball**, drag the gold ball on the screen there too.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot orbit
<div markdown>

### Circling sound

One turn every 10 seconds. Good for held notes or a busy hi-hat.

!settings orbit

Turn **spin** further right to go faster. Fully right, the sound seems to flutter.

</div>
</div>

<div class="recipe" markdown>
!shot distant
<div markdown>

### Something far off

Put the ball behind you on the left, on the near side of the ring. The sound is quiet and echoing. Good for sound effects and backgrounds.

!settings distant

If it is too quiet, turn **distance** left.

</div>
</div>

<div class="recipe" markdown>
!shot wander
<div markdown>

### Floating chords

Drag the ball to the far middle of the ring, until the head hides it, and let **drift** move it. A pad (a long, soft chord) no longer sits still.

!settings wander

The ball slips in and out from behind the head, left and right. If it moves too much, turn **drift** left.

</div>
</div>
</div>

## Turning it with an LFO

!patch lfo

Patch the **SAW** output of an LFO (a sawtooth: it rises slowly, then drops back at once) into **angle** ((3)) and the sound makes exactly one turn per LFO cycle. Use this to turn in time with your tempo. Leave **spin** in the centre.
{ .cap }

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **distance** in | +1 V adds 10 % to the knob |
| ((2)) | **room** in | +1 V adds 10 % to the knob |
| ((3)) | **angle** in | Turns the sound clockwise from where the ball was placed. +1 V is 36°, 10 V is a full turn |
| ((4)) | **in** | Audio input. From a stereo source, use L only. Each channel of a polyphonic cable is processed separately and comes out on its own channel. Send polyphonic CV to **angle** to give each one its own place. The ball shows the first |
| ((5)) | **L / R** | Audio outputs for the left and right ear |

## Right-click menu

You can normally leave these alone. If front and back sound alike, try **Front/back difference** and **Ear shape**.

| Item | What it does | Default |
|---|---|---|
| **Position** | Two sliders, left/right and front/back, for placing the ball precisely | 79 % right, 62 % front |
| **At the sides** | How a sound directly to one side is heard. **Both ears hear it** lets a little reach the far ear; **One ear only** does not | Both ears hear it |
| **Front/back difference** | How different front and back sound. **Strong** exaggerates it | Normal |
| **Ear shape** | How the shape of an ear colours the sound. Pick **Ear A** or **Ear B**, whichever makes front and back clearer to you. **None** is the simplest change in tone | Ear A |
| **Room reflections behind you** | Adds short echoes that widen the sound when it is behind you | On |

## Good to know

- **Front and back sound the same.** On speakers they nearly always do. On headphones, turn the sound slowly with **spin**, then right-click and try **Ear B** under **Ear shape** and **Strong** under **Front/back difference**. Use a bright sound: low notes alone are the hardest to place.
- **spin does nothing.** The ball is in the middle of the head. Drag it out to the ring.
- **The position is vague.** Check that both **L** and **R** are patched. Any later module that mixes left and right to mono removes the effect.
