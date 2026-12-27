# Vowel Space

Makes a synth or a drum sound like someone saying "ah" or "ee". Drag the gold point on the screen and the vowel changes, as if a mouth were moving.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect (filter) |
| Width | 8 HP |
| Voices | man / woman / child |
| Works best on | Bright sounds: saw waves, drums, noise |
| Polyphony | Up to 16 voices, each with its own vowel |

</div>

## Quick start

1. Patch the **saw wave** (SAW) of a synth into **in L** ((5)), and **out L / out R** ((6)) to your audio output. A low note works best. No source yet? **Gurgling** from [Getting started](../guide.md) also lets you hear the tone change from vowel to vowel.
2. At the default settings it already sounds like a voice saying "ah".
3. Drag the gold point on the screen ((A)) to **i**, at the top left. **The "ah" should turn into "ee".**
4. Now trace **i → e → a → o → u**. It sounds like a mouth talking.
5. Flip **voice** ((C)) to change the speaker: a man, a woman, or a child.

</div>
</div>

!patch basic

For a stereo sound, patch both **in L** and **in R**.
{ .cap }

## Reading the map

!fig map

The map for the man's voice. Its shape changes a little with **voice**.
{ .cap }

Toward the top the mouth closes; toward the bottom it opens wide. On the left the tongue is forward, on the right it is back. Put the point between two vowels to get a sound in between.

- Drag past the edge and the point slides along the border.
- Hold **Cmd** (**Ctrl** on Windows and Linux) while dragging to move slowly.
- Double-click to go back to **a**.
- The path you traced stays visible for a few seconds.

## Why it sounds like a vowel

!fig vowels

What gets louder when the same sound passes through with the point on i, a, and u. Measured.
{ .cap }

A voice starts in the throat and rings inside the mouth. Change the shape of the mouth and different pitches ring. Vowel Space puts its peaks where they were measured in real voices.

It can only boost what is already there. A smooth sound such as a sine wave will not turn into a vowel, so feed it something bright.

## ring: the opera singer's ring

!fig ring

The vowel a, with **ring** fully left and fully right. Measured.
{ .cap }

Turn **ring** ((D)) right to bring up the area around 3000 Hz. This is what lets an opera singer be heard over an orchestra, and it makes the voice sound projected.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | Screen | Drag the gold point to choose the vowel. The point always shows the current vowel | Inside the map (a) |
| ((B)) | **size** | Size of the mouth. Left is a deep voice from a large body, right is a thin voice from a small one. The note itself does not change | Mouth length 200 – 50 % (100 %) |
| ((C)) | **voice** | Whose voice it is | man / woman / child (man) |
| ((D)) | **ring** | The projected ring of an opera singer. Further right is stronger | 0 – 100 % (35 %) |
| ((E)) | **q** | How clear the vowel is. Right is sharp and whistling, left is only a light tint | ×0.25 – ×4 (×1) |
| ((F)) | **spread** | Stereo width. Only works when **out R** is patched | 0 – 100 % (30 %) |
| ((G)) | **mix** | Blend with the original sound. Fully left is the original only | 0 – 100 % (100 %) |

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default. Where a card lists **point**, drag the gold point on the screen there too.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot opera
<div markdown>

### Opera singer

Feed it a saw wave at a low pitch. The voice comes out full and carries well.

!settings opera

Add vibrato (a small, steady wobble in pitch) and it sounds even more like singing.

</div>
</div>

<div class="recipe" markdown>
!shot whisper
<div markdown>

### Whisper

Feed it noise. It sounds like someone breathing out "eh". Move the point and it turns into whispered talk.

!settings whisper

If the vowel is hard to hear, turn **q** further right.

</div>
</div>

<div class="recipe" markdown>
!shot drums
<div markdown>

### Talking drums

Feed it a drum loop. Part of the original stays in, so the beat keeps its punch.

!settings drums

For more voice, turn **mix** right.

</div>
</div>
</div>

## Let it talk by itself

!patch talk

Patch two LFOs running at different speeds into **map ↔** ((1)) and **map ↕** ((2)). The point wanders over the map and the vowel never stops changing. **Drag the point to the middle of the map first.** The default, a, is at the very bottom, so half of the up-and-down movement would be lost.
{ .cap }

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **map ↔** in | Moves the point sideways. Positive is right. From the middle, ±5 V reaches both edges |
| ((2)) | **map ↕** in | Moves the point up and down. Positive is up. From the middle, ±5 V reaches both edges |
| ((3)) | **size** in | Positive is a thinner voice, negative a deeper one. ±5 V covers the whole **size** knob |
| ((4)) | **q** in | Positive is sharper. ±5 V covers the whole **q** knob |
| ((5)) | **in L / in R** | Audio in. For a mono sound, patch **in L** only |
| ((6)) | **out L / out R** | Audio out. With **out L** alone the output is mono |

Every CV input is added to its knob, or to where you placed the point. Polyphonic signals are processed one voice at a time. Even with a mono sound, a polyphonic CV into **map ↔** gives a choir with a different vowel per voice. The gold point shows the first voice, and the small white dots show the others.

## Right-click menu

You can leave these alone for everyday use.

| Item | What it does | Default |
|---|---|---|
| **Map moves** | **Along the path i-e-a-o-u (1D)** keeps the point on the path i → e → a → o → u. Use it to step through the vowels with a single CV into **map ↔** | Freely (2D) |
| **Map position** | Two sliders to place the point precisely | a |
| **CV amounts** | How strongly, and in which direction, each CV input works. At 100 %, **size** follows 1 V/oct | size 20 %, others 100 % |
| **Glide between vowels** | How smoothly one vowel moves to the next. **Slow** takes longer | Normal (5 ms) |
| **Output level** | **Auto** keeps the volume close to the original. **Fixed** does not, and tends to be louder | Auto |
| **Spread and limiter** | **Classic (v2.0)** matches the sound of an earlier test version. Leave it on **Balanced** | Balanced |
| **Throat notch depth** | Depth of a dip in the high range, made deep in the throat. The difference is small | 50 % |

## Troubleshooting

- **It does not sound like a vowel**: the source is too smooth or too high. Try a saw wave at a low pitch. Moving the point also makes it easier to hear.
- **spread does nothing**: patch **out R**. It has no effect without it.
- **With an LFO patched, the point sticks to the bottom**: drag the point to the middle of the map, then patch the LFO.
- **Soft sounds stay quiet for a moment after a loud hit**: that is the automatic volume. Set **Output level** to **Fixed** in the right-click menu to stop it. It tends to be louder, so turn your input down first.
