# Delay Expander

An add-on for [Delay](../delay/index.md) that locks its echoes to your music. Tap a button along with the beat, or plug in a clock, and the echoes fall into time.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Add-on for Delay (does nothing by itself) |
| Works in **mode** | All four |
| Width | 2 HP |
| Where it goes | Directly to the right of Delay, no gap |
| Tempo range | 20 – 300 BPM |

</div>

## Quick start

1. Follow the [Delay page](../delay/index.md) until you can hear echoes. Leave **mode** on **Repitch**, where it starts.
2. Place this module **directly to the right** of Delay, with no gap. No cables needed.
3. Press **sync on** ((A)). If the light above it comes on, the two are connected.
4. Set **time** on Delay to around 11 o'clock. Hover over it: it should say **1/4**.
5. Count a steady 1-2-3-4 and press **tap** ((B)) on each count, four or five times. Play one short note: **the echoes should come back at the speed you counted.**

If music is already playing, tap along with its beat.

</div>
</div>

!patch basic

The narrow module on the right is Delay Expander. Gold rings mark what you touched in steps 3 and 4. Audio cables go to Delay only. The light above **sync on** is dark here, but it will be lit on yours.
{ .cap }

## What syncing changes

!fig beat

Blue is the note you played; the bars after it are echoes. Without sync they miss the beat lines; with sync they land on them. An illustration.
{ .cap }

## Choose a note length with time

While **sync on** is active, the **time** knob on Delay selects a note length instead of seconds.

The display shows note lengths, not beats: **1/4** is a quarter note, which is **one beat**. **1/8** is half as long, **1/2** is twice as long.

!fig notes

The knob is split into eight zones. Start with **1/4** (one beat), shown in gold.
{ .cap }

| **time** shows | Echo comes back after | At 120 BPM |
|---|---|---|
| 1/32 | ⅛ beat | 0.06 s |
| 1/16 | ¼ beat | 0.13 s |
| 1/8 | ½ beat | 0.25 s |
| **1/4** | 1 beat | 0.5 s |
| 1/2 | 2 beats | 1 s |
| 1/1 | 4 beats | 2 s |
| 2/1 | 8 beats | 4 s |
| 4/1 | 16 beats | 5 s (the limit) |

Delay can't go beyond 5 seconds. Longer combinations stop at 5 s and won't match the beat.

## Set the tempo from a clock

If a clock already runs your sequencer, you can use it instead of tapping.

!patch clock

Just add the green cable. The audio cables stay as in the diagram above, so they are left out here.
{ .cap }

1. Patch a clock that pulses **once per beat** into **g&#97;te in** ((1)) and turn on **sync on** ((A)).
2. Start the clock. **From the second pulse on, the echoes should land on the beat.**

Leave the cable in and the echoes follow when you change the tempo of your music. If you unplug it, the last tempo is kept.

**cl&#111;ck out** ((3)) sends a pulse at the same spacing as the echoes, so you can trigger an envelope or another module at that rate. It's optional.

If you tap while a clock is patched in, your taps take over. Press **reset** ((C)) to follow the clock again.

## Buttons

| | Button | What it does |
|---|---|---|
| ((A)) | **sync&nbsp;on** | Turns tempo sync on or off. The light above it is lit while on. Off by default |
| ((B)) | **tap** | Sets the tempo from your taps, averaging the last three gaps. The light above it blinks at the echo rate |
| ((C)) | **reset** | Forgets the tapped tempo and follows the clock at **g&#97;te in**. With nothing patched, it returns to the speed it had before you tapped. **cl&#111;ck out** also starts counting again from that moment |

## Settings to try

<div class="recipes" markdown>
<div class="recipe" markdown>
<div markdown>

### Classic echo

One echo per beat. For voice and melodies.

<p class="set"><span class="chip"><b>sync on</b> on</span><span class="chip"><b>time on Delay</b> 1/4</span></p>

</div>
</div>

<div class="recipe" markdown>
<div markdown>

### Double-time

An echo every half beat makes a simple rhythm sound twice as busy. For drums and short notes.

<p class="set"><span class="chip"><b>sync on</b> on</span><span class="chip"><b>time on Delay</b> 1/8</span></p>

Too busy? Turn down **wet** on Delay.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **g&#97;te in** | A clock that sets the tempo. One pulse counts as one beat. Pulses must be 0.2 – 3 s apart |
| ((2)) | **reset** in | A trigger here does the same as the **reset** button |
| ((3)) | **cl&#111;ck out** | A 10 V pulse at the echo rate. Runs even with **sync on** off |

## Good to know { #trouble }

- **The sync on light stays dark.** Check that the module touches the *right* side of Delay. It won't work on the left, or with another module in between.
- **The echo became very slow when I pressed sync on.** No tempo has been set yet, so it starts from one that matches the current spacing. Set **time** to **1/4** and press **tap** a few times.
- **The echoes aren't as fast as I tapped.** Check that **time** on Delay shows **1/4**. Other note lengths are a multiple or a fraction of your tapping speed.
- **One press of tap does nothing.** It measures the gap between taps, so it needs at least two.
- **My fast clock gives the wrong tempo.** Pulses less than 0.2 s apart are ignored. Use an output that pulses once per beat.
