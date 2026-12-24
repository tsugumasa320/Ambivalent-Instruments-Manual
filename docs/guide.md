# Getting started

From an empty rack to your first sound, plus the few basics that apply to every module.
{ .lead }

## Install { #install }

1. Open the [Ambivalent Instruments page in the VCV Library](https://library.vcvrack.com/Ambivalent-Instruments), log in and subscribe. It's free.
2. In VCV Rack, log in from the **Library** menu, choose the update, and restart Rack when it finishes.

## Make your first sound

You need only two modules: **Gurgling**, which makes water sounds on its own, and **Audio 2**, which comes with Rack and sends sound to your speakers.

!patch one

A bright gold ring marks a knob you move from its starting position.
{ .cap }

1. Right-click an empty spot in the rack. The module browser opens. Search for `Gurgling` and click it.
2. Search for `Audio` the same way and add **Audio 2**. If your rack already has an Audio module, use that one. In its black display, click the line with the device name and choose your speakers or headphones.
3. To avoid a loud surprise, first turn **LEVEL** on Audio 2 left to about 9 o'clock.
4. Drag from **out L** on Gurgling to **L/MON** on Audio 2, and from **out R** to **RIGHT**. You hear a rough gurgle.
5. On Gurgling, turn **density** left, almost all the way, and **clarity** left to 1 o'clock. Set **freq** to about 8:30. **You should hear single drips of water.**
6. Turn **LEVEL** up slowly until the volume is comfortable.

Knob positions are given like the hour hand of a clock. If you hear nothing at all, see [No sound?](#no-sound)

!fig clock

### Add an effect

Put an effect *between* the source and Audio, and the sound passes through it. Here, [Delay](delay/index.md) adds echoes.

!patch two

1. Add `Delay` to the right of Gurgling.
2. Unplug the two cables from Audio 2 by dragging them off its jacks.
3. Patch **out L / out R** on Gurgling into **in L / in R** on Delay, and **out L / out R** on Delay into **L/MON / RIGHT** on Audio 2. L goes to L, R goes to R.
4. Press the button at the top left of Delay three times, until the light at the far right (**png^2**) is on.
5. Turn **time** to just before 11 o'clock, **fb** to just past 1 o'clock and **wet** to 11 o'clock. **The drips should bounce from side to side.** Headphones make this easier to hear.

### Let something turn the knobs

An LFO is a module that makes a slow, repeating signal. Patch it into a jack and it turns the knob for you.

!patch three

1. Search for `LFO` and add the **LFO** by VCV at the far left.
2. Patch **SIN** on the LFO (a smooth up-and-down wave) into **dens** on Gurgling. This jack moves the **density** knob's setting.
3. Turn **FREQ** on the LFO left to about 10 o'clock to slow it down. **The bubbles should build up and thin out every few seconds.**

Any knob that has a jack can be moved by a signal like this. It is the heart of modular.

## Three kinds of signals

Everything travels through the same cables, but signals do three different jobs. Our patch pictures use a colour for each one. In Rack itself, cable colours have no meaning.

!fig signals

## Reading this manual

!fig legend

Point at a letter or number in the text and the matching spot on the panel lights up.

## Handling knobs

| To do this | Do this |
|---|---|
| See the name and value | Point at the knob |
| Go back to the starting value | Double-click |
| Type an exact value | Right-click |
| Move in fine steps | Hold ++ctrl++ (Mac: ++cmd++) while dragging |

You can't break anything. When you get lost, double-click the knobs and start over.

## Works the same on every module

- **Left and right.** With only one cable, use **in L**. Stereo effects send it to both sides.
- **Knob and jack together.** A signal at a jack is normally added to the knob's position. Set the knob first; the signal moves it from there.
- **Chords.** Effects accept polyphonic cables and treat each note separately. [Grainer](grainer/index.md) and [Loop](loop/index.md) are the exceptions: they mix the notes into one.
- **Compare with and without.** Right-click the panel and choose **Bypass**. An effect then lets the sound through unchanged.
- **More options.** Some modules have extra settings in the same right-click menu. Their pages list them.

## No sound? { #no-sound }

1. Is a device selected on **Audio 2**?
2. Do the cables run from an *output* to an *input*? On our panels, output *jacks* sit in a brown ring.
3. Does the module make sound by itself? Effects need something going in.
4. Is a level knob such as **LEVEL**, **out**, **gain** or **volume** all the way down?

## Words you will meet

| Word | Meaning |
|---|---|
| **CV** | Control voltage: a signal that turns a knob for you |
| **Gate** | An on/off signal: on while a key is held |
| **Trigger** | A very short on signal that starts something |
| **Clock** | Evenly spaced pulses that set the tempo |
| **V/Oct** | The standard pitch signal. +1 V raises the note by one octave |
| **LFO** | A module that makes a slow, repeating signal for turning knobs |
| **Dry / wet** | The original sound / the sound with the effect |
| **Feedback** | Sending the output back into the input |
| **Harmonics** | Quieter, higher tones inside a sound. They decide whether it is soft or bright |
| **Hz, kHz** | How high a sound is. Low bass is around 60 Hz; cymbals shine at 10 kHz and above |
| **dB** | How loud a sound is. +6 dB doubles the signal; −6 dB halves it |
| **Polyphonic** | One cable carrying up to 16 signals, such as the notes of a chord |
| **HP** | Unit of module width. 1 HP is 5.08 mm |
