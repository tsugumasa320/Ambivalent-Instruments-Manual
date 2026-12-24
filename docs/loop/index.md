# Loop

Press the red button to record, press it again and the sound repeats. Then add more on top, play it backwards or slow it down.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo looper |
| Width | 6 HP |
| Loop length | Up to 20 seconds |
| Saving | The loop is saved with your patch |
| Polyphony | All channels are mixed into one |

</div>

## Quick start

1. Patch a sound source into **in L / in R** ((4)), and **out L / out R** ((7)) to your audio output. No source yet? Use **Gurgling** from [Getting started](../guide.md). For now you simply hear the source.
2. Click the red button ((B)) once. It glows, and a red band grows on the screen ((A)). You are recording.
3. Wait about 3 seconds and click again. The band closes into a ring and starts to turn.
4. As soon as it turns, unplug the cables from **in L / in R**. Left in, the sound keeps piling up on itself. **With nothing going in, you should still hear the sound repeating.**

To erase it, hold the red button down for 0.6 seconds. The screen says "press" when the loop is empty.

</div>
</div>

!patch basic

Every knob is at its default. For a mono source, use **in L** alone.
{ .cap }

## One red button, two ways to press

A **short press** starts and ends a recording. **Holding** it down erases.

!fig states

On the left, an enlarged view of the screen. What the button does depends on how long you press it.
{ .cap }

- Recording starts and ends the moment you press **down**, not when you let go. Press on the beat.
- When you hold the button, a recording starts first and the screen turns red. Keep holding: "erase" appears and everything is cleared.
- **undo** ((C)) cannot bring back an erased loop.
- After 20 seconds, recording ends by itself and the loop starts. Pressing the red button after that starts a new take; if you did so by mistake, press **undo** to throw it away.

### Reading the screen

| What you see | What it means |
|---|---|
| Yellow pin | The spot you are hearing. The ring turns beneath it. Red while recording |
| White waveform | The recorded sound. Longer lines are louder. Top half is left, bottom half is right |
| Dashed gold line | The join between the end and the start of the loop |
| Number at top left | Length of the loop. While recording, seconds recorded so far |
| Light blue waveform | **freeze** ((E)) is on |

While recording, the red band shrinks to half each time it completes the ring, then grows again. It does not show the time left; go by the number.

## Adding layers, and stopping

While the loop plays, anything you play is added to it **without pressing any button**. You hear the added sound from the next time around.

!fig layers

With **freeze** on, a new sound is heard once and does not stay in the loop. Measured.
{ .cap }

Press **freeze** ((E)) when you have enough layers. The loop stays as it is, and you can play freely over it. Press it again to go back to adding layers.

If the loop gets crowded, turn **keep** ((F)) down to around 2 o'clock (70 %). Older sounds fade little by little and leave room for new ones.

## New takes and undo

A short press while the loop plays **records a new loop to replace it**; it does not add a layer. The old loop keeps playing while you record.

!fig undo

Take 2 replaces take 1 when its recording ends. **undo** brings take 1 back. Measured.
{ .cap }

| When you press **undo** ((C)) | What happens |
|---|---|
| After a new take | The previous loop returns. Press again for the newer one |
| While recording | The recording is thrown away and the old loop carries on |
| When its light is off | Nothing: there is no loop to go back to |

You can go back one loop only. A recording you throw away with **undo** does not count as one. Layers added on top cannot be undone separately.

## Speed and direction

**rate** ((D)) sets how fast the recorded loop plays. Recording itself always happens at normal speed.

!fig rate

The same sound with **rate** in three positions. Measured.
{ .cap }

| **rate** position | What you hear |
|---|---|
| Fully right (2x) | Twice as fast, one octave higher |
| Half past 2 (1x) | As recorded (default) |
| Just past 1 o'clock (0.5x) | Half speed, one octave lower |
| 12 o'clock (0x) | Stopped |
| Left of 12 o'clock (negative) | Backwards. Half past 9 (−1x) is normal speed |

Double-click the knob to return to 1x.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | Screen | The recorded sound and the spot you are hearing | |
| ((B)) | Red button | Short press: start or end a recording. Hold for 0.6 s: erase everything | |
| ((C)) | **undo** | Returns to the previous loop. While recording, throws that recording away. Lit yellow when it can be used | |
| ((D)) | **rate** | Speed and direction of the loop | −2x – 2x (1x) |
| ((E)) | **freeze** | While on, nothing is added to the loop | On / Off (Off) |
| ((F)) | **keep** | How much of the loop is left after each pass. Fully right, it never fades | 0 – 100 % (100 %) |
| ((G)) | **mix** | Fully left is the input only, fully right is the loop only. In the centre you hear both at full level | 0 – 100 % (50 %) |

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default. Record a short loop first, then turn them.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot reverse
<div markdown>

### Backwards

Sounds swell up and stop short. Good for anything that rings and fades, such as piano or guitar.

!settings reverse

Try this: turn **freeze** off, play over the loop at −1x, then return **rate** to 1x. Only the sounds you added are now backwards.

</div>
</div>

<div class="recipe" markdown>
!shot slow
<div markdown>

### Low and slow

One octave lower and twice as long. Voices and bells turn into a heavy backdrop.

!settings slow

Move **rate** gently and the pitch bends like tape.

</div>
</div>

<div class="recipe" markdown>
!shot layers
<div markdown>

### Slowly changing layers

Keep playing single, spaced-out notes. Old ones fade away as new ones take their place. For slow melodies.

!settings layers

A note is almost gone after about 8 passes. Turn **keep** right to hold on to it longer.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **reset** in | Each trigger or clock pulse sends the loop back to its start. A note played at the very moment it jumps back is recorded with a slightly softer start |
| ((2)) | **rec** in | Records while a gate is on, then loops when it goes off. A long gate never erases |
| ((3)) | **freeze** in | Turns **freeze** on while a gate is on |
| ((4)) | **in L / in R** | Audio. **in L** alone feeds both sides; **in R** alone is heard on the right only. Slow signals such as CV can be recorded in the first take but not layered on top |
| ((5)) | **rate** in | +1 V makes it 0.2x faster. Knob and signal together stay within −2x – 2x |
| ((6)) | **place** in | Moves the spot you hear: +1 V jumps ahead by 9 % of the loop, −1 V back by 9 % (up to ±5 V) |
| ((7)) | **out L / out R** | Audio |

Patch a stepped signal, such as a random one, into **place** and the loop sounds as if it were cut up and rearranged.

## Right-click menu

| Item | What it does | Default |
|---|---|---|
| **Loop tone (low-pass)** | Muffles the loop as you move it left. The input is not affected | 20000 Hz (no change) |
| **Shortest take** | Recordings shorter than this are ignored, in case you press twice by accident. 30 – 230 ms | 130 ms |
| **Erase loop and undo take** | Erases everything, like holding the red button | |
| **Original 2.1 sound** | For patches made with old test versions. Leave it off | Off |

## Good to know

- **The loop gets busier and busier.** If your source keeps sounding, it is added again on every pass. Press **freeze** ((E)) after recording, or unplug the input.
- **I can't hear what I recorded.** Check that **mix** ((G)) is not fully left and that **rate** ((D)) is not stopped at 12 o'clock. With a low **keep** ((F)), the loop disappears after a few passes.
- **What I play is not heard right away.** **mix** is fully right. Return it to the centre (double-click) to hear the input as you play.
- **Nothing is recorded from the rec jack.** With a very short trigger, the recording is too short and is thrown away. Use a gate that stays on for as long as you want to record.
- **I wanted to erase, but it started recording.** You let go before 0.6 seconds. Press **undo** to throw that recording away, then hold again until the screen says "press".
- **I deleted the module by mistake.** Undo it in Rack (Ctrl+Z, or Cmd+Z on Mac) and the loop comes back too. If you save the patch after deleting, the loop is lost.
