# Delay

An echo effect. Set how fast the sound comes back with one big knob, and choose from four kinds of repeats with one button.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect |
| Width | 8 HP |
| Time between echoes | 0.001 – 5 seconds |
| Polyphony | Up to 16 notes, each with its own echo |
| Tempo sync | With [Delay Expander](../delay-expander/index.md) |

</div>

## Quick start

1. Patch a sound source into **in L / in R** ((5)), and **out L / out R** ((6)) to your audio output. No source yet? Use **Gurgling** with the drip settings from [Getting started](../guide.md).
2. Turn **time** ((B)) left to around 11 o'clock (0.5 s). It starts at 2.5 s, which is too long to hear the effect right away.
3. Play a short sound. **It should come back every half second, quieter each time.** Not sure? Turn **wet** ((F)) fully left to compare with no echo.
4. **fb** ((D)) sets how *many* repeats you get; **wet** sets how *much* echo you hear. With **wet** fully right, the original sound almost disappears.

</div>
</div>

!patch basic

**time** is at 11 o'clock. The bright gold ring marks a knob moved from its starting position. For a mono source, use **in L** alone.
{ .cap }

## Four modes

Press **mode** ((A)) to step through them. The green light shows the current one. The same short note comes back like this:

!fig modes

Time runs left to right. The note you played is at the far left; everything after it is the echo. **time** is 0.5 s. Measured.
{ .cap }

| Mode | What the repeats do | What **mod** ((E)) adds |
|---|---|---|
| **Repitch** | Come back as they are: the classic echo. Turning **time** bends their pitch, like tape | Pitch drifts slowly |
| **Octave** | Rise one octave each time around. Good for sparkling chords | Volume pulses (tremolo) |
| **Reverse** | Play backwards, for dreamlike swells | A wider, thicker sound (chorus) |
| **Ping-Pong** (png^2 on the panel) | Alternate left, right, left | Pitch drifts slowly |

In **Octave**, setting **time** below 0.025 seconds does not bring the sound back any sooner. Below 0.05 seconds, low chords sound a little muddy.

**Reverse** records a stretch as long as **time**, then plays it backwards. When you move **time**, the new length starts with the next stretch.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **mode** | Selects Repitch → Octave → Reverse → Ping-Pong | (Repitch) |
| ((B)) | **time** | Time until the sound comes back. 10 o'clock is about 0.1 s, 11 o'clock 0.5 s, 12 o'clock 2.5 s | 1 ms – 5 s (2.5 s) |
| ((C)) | **tone** | Brightness of the echoes. Left is muffled, right is light and thin, centre changes nothing (**Reverse**: only the left side works) | 0 – 100 % (50 %) |
| ((D)) | **fb** | How many repeats you get (feedback). Fully left gives just one | 0 – 95 % (50 %) |
| ((E)) | **mod** | Adds movement to the echoes. Each mode moves differently. Leave it at 0 to begin with | 0 – 100 % (0 %) |
| ((F)) | **wet** | Mix of original and echo. Fully left is original only, fully right is almost only echo | 0 – 100 % (50 %) |

### Brightness with tone

!fig tone

Where a line drops, that part gets quieter. Turning left removes high sounds; turning right removes low ones. The numbers are **tone** values. At 50 %, nothing is removed.
{ .cap }

In **Reverse** mode, **tone** only darkens the sound. Nothing changes above 40 %.

### The path of the sound

!fig flow

**fb** goes back from a point before **tone**, so **tone** affects every repeat by the same amount.
{ .cap }

## Settings to try

Bright gold rings mark the knobs to move from their starting positions. Right-click a knob to type its value.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot slapback
<div markdown>

### Slapback

A short echo right behind the sound. You hear a fuller sound rather than an echo. For drums, guitar and voice.

Leave **mode** on Repitch, where it starts.

!settings slapback

</div>
</div>

<div class="recipe" markdown>
!shot shimmer
<div markdown>

### Shimmer

Each repeat climbs an octave and leaves a sparkle above your chords. Try slow chords or single, spaced-out notes.

From the starting mode, press **mode** once for Octave.

!settings shimmer

If it gets too bright, turn **tone** further left.

</div>
</div>

<div class="recipe" markdown>
!shot wide
<div markdown>

### Wide echoes

Repeats jump from side to side. Try it on a melody that sits in the centre. Easiest to hear on headphones.

From the starting mode, press **mode** three times for Ping-Pong.

!settings wide

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **time** in | +1 V is like turning the knob right by 10 % of its travel |
| ((2)) | **tone** in | +1 V adds 10 % |
| ((3)) | **fb** in | +1 V adds 10 %, up to 95 % |
| ((4)) | **wet** in | +1 V adds 10 % |
| ((5)) | **in L / in R** | Audio. If only one is patched, it feeds both sides |
| ((6)) | **out L / out R** | Audio |

## Good to know

- **The echo comes far too late.** The default **time** is 2.5 s. Turn it left to 10–11 o'clock.
- **Turning time doesn't change the sound right away.** In **Reverse**, the current stretch plays to its end first. The longer **time** is, the longer the wait.
- **I want it locked to the beat.** Place [Delay Expander](../delay-expander/index.md) directly to the right. It works in all four modes.
- **It keeps ringing.** **fb** stops at 95 %, so the sound always fades, but slowly at long times. Turn **fb** down to clear it.
