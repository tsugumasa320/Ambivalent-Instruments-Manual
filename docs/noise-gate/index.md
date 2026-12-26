# Noise Gate

Lets loud sounds through and silences quiet ones. Use it to remove hiss between notes, or to chop a sound into a rhythm.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Stereo effect |
| Width | 6 HP |
| Modes | Gate (mutes quiet parts) / Duck (turns down during loud parts) |
| Polyphony | Up to 16 channels, each with its own g&#97;te |

</div>

## Quick start

Here, "open" means the sound passes and "closed" means it is turned down.

1. Mix a drum with a quiet noise source and patch it into **in L** ((3)). Take **out L / out R** ((5)). A noisy recording works too.
2. Unplug the drum so that only the noise is left, and turn **thresh** ((B)) fully left. You can hear the noise.
3. Turn **thresh** slowly right and stop when the noise disappears and the **open** light ((C)) goes out.
4. Plug the drum back in. **It should sound as before, with silence between the hits.**

</div>
</div>

!patch basic

Leave **floor** ((D)) fully left, its default.
{ .cap }

## Reading the screen

The screen ((A)) shows the level over the last 2 seconds. The right edge is now.

!fig screen

Enlarged view of the screen with short hits and a little noise. Measured.
{ .cap }

Place the **thresh** line **below the peaks you want to hear and above the noise**. 

Bars stay gold for a moment after dropping below the line. This avoids abrupt cuts; **hold** ((F)) sets how long.

When **side** ((2)) is patched, the screen shows the level of **side** instead.

## What the five knobs control

!fig times

Top: the sound coming in. Bottom: the volume going out. Measured.
{ .cap }

**thresh** alone is enough to start with. Reach for the others when you hear one of these:

| What you hear | What to turn |
|---|---|
| Notes end too abruptly | **release** ((G)) to the right |
| The sound stutters | **hold** ((F)) to the right |
| A click at the start of notes | **attack** ((E)) slightly to the right |
| The gaps are unnaturally silent | **floor** ((D)) to around −20 dB |

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | Screen | Level over the last 2 s and the **thresh** line | |
| ((B)) | **thresh** | The level a sound must reach to pass. Further right lets only louder sounds through. 0 dB is roughly the loudest sound to expect | −80 – 0 dB (−40 dB) |
| ((C)) | **open** light | Lit while the g&#97;te is open (the sound passes) | |
| ((D)) | **floor** | Volume while closed. Fully left is silence, fully right means no effect | silence (−inf) – 0 dB (silence) |
| ((E)) | **attack** | Time to open fully | 0.05 – 100 ms (1 ms) |
| ((F)) | **hold** | How long it waits before closing once the sound gets quiet. Actual time is about 25 ms longer than shown | 1 – 1000 ms (20 ms) |
| ((G)) | **release** | Time to close | 5 – 2000 ms (100 ms) |
| ((H)) | Red button | Keeps the g&#97;te open however quiet the sound is. Press again to release. The red line shows its link to **open** ((4)), which stays at 10 V | Off / On (Off) |

## Opening it with another sound

Patch a second sound into **side** ((2)) and its level opens and closes the g&#97;te. What you hear is still the sound at **in L / in R** ((3)).
Choose how it reacts with **Mode** in the right-click menu.

!fig duck

The same kick at **side**, with a continuous sound at **in L**. Measured.
{ .cap }

- **Gate** (default) – You hear the sound only while **side** is sounding.
- **Duck** – The sound drops to **floor** while **side** is sounding. **attack** becomes the time to drop, **release** the time to recover.

!patch duck

## Settings to try

Gold rings mark the knobs that differ from the default. Leave any knob not listed at its default.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot clean
<div markdown>

### Hide the hiss

Turns the noise between notes down to a tenth. It stays faintly audible, which sounds natural.

!settings clean

Readjust **thresh** so that it sits just above your noise on the screen.

</div>
</div>

<div class="recipe" markdown>
!shot chop
<div markdown>

### Chopped pad

Pad into **in L**, a sequencer's gate signal into **side**. A held chord becomes a rhythm.

!settings chop

Turn **release** right for longer tails.

</div>
</div>

<div class="recipe" markdown>
!shot duck
<div markdown>

### Kick ducks the bass

Bass into **in L**, kick into **side**. The bass steps back on every kick, so the low end stays clear.

!settings duck

Select **Duck** under **Mode** in the right-click menu.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **thresh** in | +1 V raises it by 8 dB |
| ((2)) | **side** in | Sound or gate signal that does the opening. With nothing patched, the input opens the g&#97;te by itself |
| ((3)) | **in L / in R** | Audio. **in L** alone feeds both sides |
| ((4)) | **open** out | 10 V while open (or while the red button ((H)) is lit), 0 V while closed. Use it to trigger other modules from a sound |
| ((5)) | **out L / out R** | Audio |
| ((6)) | **env** out | How far the g&#97;te is open, 0 – 10 V |

In **Duck** mode, **env** and **open** go high while the sound is turned down, and the red button ((H)) keeps it turned down.

## Right-click menu

| Item | What it does | Default |
|---|---|---|
| **Mode** | **Gate** turns quiet parts down. **Duck** turns the sound down during loud parts | Gate |
| **Hysteresis** | How far below **thresh** the level must fall before the g&#97;te closes. Higher values reduce stuttering | 3 dB |
| **Detector low cut** | Ignores low frequencies when measuring the level. The sound itself is not filtered | Off |
| **Lookahead** | Opens slightly early so the start of a note is not cut off. Delays the sound by the same 1 – 5 ms | Off |
| **SSD1306 display** | Cosmetic only: makes the screen look like a small black-and-white hobby-electronics display (SSD1306). Safe to ignore | Off |

## Good to know

- **The g&#97;te never closes.** Check that the red button ((H)) is not lit. Press it to turn it off.
- **I hear nothing.** **thresh** ((B)) is too high. Play a sound and turn it left until the bars on the screen turn gold.
- **The noise won't go away.** If the noise sits just below the line on the screen, a g&#97;te that has opened cannot close again. Set **thresh** about 5 dB above the noise.
- **A gate signal at side closes too early.** This happens when **Detector low cut** in the right-click menu is on. Set it back to Off (the default).
