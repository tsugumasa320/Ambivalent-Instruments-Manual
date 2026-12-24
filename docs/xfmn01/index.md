# XFMN01

A sound source that plays as soon as you connect it. Three pairs of knobs take you from metallic tones to raging noise.
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| Type | Sound source (FM synth) |
| Width | 16 HP |
| Pitch range | 1 Hz – 1 kHz |
| Built in | Filter and delay |
| Output | Stereo, one note at a time |

</div>

</div>
</div>

## Quick start

!!! warning "It starts loud and never stops"
    Turn down your mixer or speakers before connecting it. To stop it, unplug the cable or turn down the mixer.

1. Connect **out L / out R** ((8)) to your audio output. A steady buzz means it works.
2. Turn both **freq** and <u>**freq**</u> ((K)) slightly left, to 3 o'clock. The sound drops by almost an octave.
3. Turn **ratio** and <u>**ratio**</u> ((I)) to about 9 o'clock. The tone gets richer. Keep going slowly and a clang like struck metal creeps in.
4. Flip **mode** ((A)) down. It gets rougher at **wide**, and wildest at **chaos**.

## Underlined means the second voice

Two identical sound makers, called voices, live inside.
**index**, **ratio** and **freq** without a line belong to the first, heard mostly on the left.
Underlined <u>**index**</u>, <u>**ratio**</u> and <u>**freq**</u> belong to the second, heard mostly on the right.

Not sure where to start? Set both knobs of each pair to the same position and treat them as one sound. Then nudge one **freq** slightly to spread it across the speakers.

## What is FM?

An unheard wave rapidly shakes the wave you hear. The harder it shakes, the more overtones (higher tones stacked on the note) appear, and the brighter and more complex it sounds.

!fig fm

The idea, drawn as a sketch.
{ .cap }

- **freq** ((K)) — how high the note is
- **index** ((G)) — how hard it is shaken
- **ratio** ((I)) — how fast it is shaken, as a multiple of **freq**

!fig index

On the right, more spikes mean a richer sound. **freq** is 220 Hz and **mode** is **pure** throughout. Measured from the module.
{ .cap }

In the **index 0.1** row, the wave is square even though it is barely shaken, because strong distortion is always applied at the end. For a rounder sound, turn **cutoff** ((L)) left.

!!! tip "Turning index changes nothing?"
    With **ratio** at exactly 2, **index** is barely audible. Try 3, or an in-between value such as 7.3.

## Three modes

**mode** ((A)) sets how much the two voices disturb each other.

!fig modes

On the right, separate spikes (**pure**) mean a clear pitch. When they melt into one smooth hill (**wide**, **chaos**), you hear noise. **freq** at 220 Hz, **mix** at 0, everything else at its default. Measured from the module.
{ .cap }

| Mode | How it sounds | Good for |
|---|---|---|
| **pure** | Clear pitch; every change of **ratio** is easy to hear | Melodies, bass, metallic tones |
| **wide** | Noise mixes in and blurs the pitch | Thick, gritty drones |
| **chaos** | Pitch falls apart | Sound effects, broken machines |

## Play a melody

!patch melody

1. Send your sequencer's pitch (V/Oct) to **both** **freq** and <u>**freq**</u> inputs ((5)).
2. Patch an envelope (a signal that shapes loudness) into the **gain** input ((3)). The constant tone stops, and you hear only the notes you play.
3. To tune it with other sound sources, right-click each **freq** knob and type `261.63`, the note C in Hz. The default, 440 Hz, is an A, so it would sound out of tune.

## Controls

| | Control | What it does | Range (default) |
|---|---|---|---|
| ((A)) | **mode** | How the two voices disturb each other | pure / wide / chaos (pure) |
| ((B)) | **Octaver** | **sub** adds lower tones, **upper** adds tones about an octave higher | upper / bypass / sub (bypass) |
| ((C)) | **filter** | **lp** removes highs, **hp** removes lows, **bp** keeps only one band | hp / bp / lp (lp) |
| ((D)) | **time** | Spacing of the echoes. Left of 10 o'clock it stays at about 0.02 s; 1:30 is 0.5 s | 0.02 – 5 s (0.02 s) |
| ((E)) | **fb** | How many times the echo repeats | 0 – 0.95 (0.3) |
| ((F)) | **mix** | Loudness of the echo. The original does not get quieter | 0 – 1 (0.35) |
| ((G)) | **index** / <u>**index**</u> | How hard the wave is shaken | 0.1 – 5 (4 / 2) |
| ((H)) | **gain** | Final level. Distorts when pushed | −24 – +24 dB (0 dB) |
| ((I)) | **ratio** / <u>**ratio**</u> | How fast it is shaken. Whole numbers sound cleaner, in-between values metallic | 0.1 – 15 × (1) |
| ((J)) | **Q** | Emphasis around **cutoff**. Further right is more pronounced | 0.2 – 6 (0.8) |
| ((K)) | **freq** / <u>**freq**</u> | Pitch | 1 Hz – 1 kHz (440 Hz) |
| ((L)) | **cutoff** | Where the filter starts to work. Most of the change is left of 9 o'clock | 200 Hz – 12 kHz (12 kHz) |

## Settings to try

Right-click a knob to type a value.

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot metal
<div markdown>

### Struck metal

A low, humming sheet of metal. Give it a short envelope and it becomes a bell or a drum.

<p class="set"><span class="chip"><b>time</b> 0.38 s</span><span class="chip"><b>fb</b> 0.55</span><span class="chip"><b>mix</b> 0.4</span><span class="chip"><b><u>index</u></b> 5</span><span class="chip"><b>ratio</b> 3.51</span><span class="chip"><b><u>ratio</u></b> 7.13</span><span class="chip"><b>freq</b> 110 Hz</span><span class="chip"><b><u>freq</u></b> 111.54 Hz</span><span class="chip"><b>cutoff</b> 2500 Hz</span></p>

Next, nudge the two **ratio** knobs. Tiny moves change the ring.

</div>
</div>

<div class="recipe" markdown>
!shot bass
<div markdown>

### Wide bass

Two voices, very slightly apart, spread a low note across the speakers.

<p class="set"><span class="chip"><b>mix</b> 0</span><span class="chip"><b>index</b> 2</span><span class="chip"><b><u>ratio</u></b> 2</span><span class="chip"><b>freq</b> 55 Hz</span><span class="chip"><b><u>freq</u></b> 55.38 Hz</span><span class="chip"><b>Q</b> 1.5</span><span class="chip"><b>cutoff</b> 900 Hz</span></p>

For more bite, turn **cutoff** right.

</div>
</div>

<div class="recipe" markdown>
!shot machine
<div markdown>

### Sick machine

Low, restless noise piling up in the delay. Use it as a background.

<p class="set"><span class="chip"><b>mode</b> chaos</span><span class="chip"><b>Octaver</b> sub</span><span class="chip"><b>time</b> 0.83 s</span><span class="chip"><b>fb</b> 0.7</span><span class="chip"><b>mix</b> 0.6</span><span class="chip"><b>index</b> 3</span><span class="chip"><b><u>index</u></b> 3</span><span class="chip"><b>freq</b> 55 Hz</span><span class="chip"><b><u>freq</u></b> 41.68 Hz</span><span class="chip"><b>Q</b> 2</span><span class="chip"><b>cutoff</b> 700 Hz</span></p>

Lower **fb** to clear some space.

</div>
</div>
</div>

## Jacks

| | Jack | Signal |
|---|---|---|
| ((1)) | **time** in | +1 V equals 10 % of the knob's travel |
| ((2)) | **mix** in | +1 V adds 0.1 |
| ((3)) | **gain** in | Opens and closes the level: silent at 0 V, the **gain** knob's level at 10 V |
| ((4)) | **cutoff** in | +1 V adds 400 Hz |
| ((5)) | **freq** / <u>**freq**</u> in | V/Oct: +1 V is one octave up, to a limit of 1 kHz |
| ((6)) | **ratio** / <u>**ratio**</u> in | +1 V adds 0.25 |
| ((7)) | **index** / <u>**index**</u> in | +1 V adds 2 |
| ((8)) | **out L / out R** | Audio |

## Good to know

- **It won't stop.** That is normal. To hear only the notes you play, patch an envelope into the **gain** input ((3)).
- **I patched the gain input and the sound vanished.** That input is silent at 0 V. Send it a 0–10 V signal.
- **My melody stops climbing.** Pitch tops out at 1 kHz. Lower **freq** and play in a lower range.
- **Only one voice follows my melody.** Patch V/Oct into both **freq** and <u>**freq**</u>.
