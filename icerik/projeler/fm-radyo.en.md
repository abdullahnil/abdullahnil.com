---
baslik: FM Radio Receiver Circuit
ozet: A single-transistor super-regenerative FM receiver. We designed the schematic and PCB as a team and made the board at home; broadcasts in the 87.5–108 MHz band played through the speaker.
sonuc: The circuit that failed on a breadboard received FM radio on a homemade PCB
tur: Electronics · Analog Electronics II project
etiketler: Analog electronics, RF, KiCad, Proteus, PCB fabrication
rol: I worked on the design with the team and prepared the project documentation and the report. Batuhan Albay led the technical planning and did the soldering; Merve Nur Edikli handled the board fabrication.
---
## Goal

For the Analog Electronics II course: design an FM radio receiver with few, easy-to-find components, draw its PCB,
make the board at home and get it working.

## How it works

The heart of the circuit is a single S9018 transistor. In the **super-regenerative** design this transistor works
as an oscillator that keeps starting and stopping; the weak signal from the antenna changes how fast each
oscillation builds up. This gives a very high gain from one transistor. When the receiver is tuned to the edge of
the tuned circuit's resonance curve, frequency changes become amplitude changes and are heard as audio
(**slope detection**).

![Block structure: antenna, super-regenerative receiver, preamplifier, power amplifier, speaker](fm-radyo-blok.webp "The signal passes through three stages from antenna to speaker")

- **Receiver (S9018):** the L1 coil and the C3 trimmer select the station; the RV1 potentiometer sets the sensitivity.
- **Preamplifier (BC547):** amplifies the few-millivolt audio at the receiver output.
- **Power amplifier (LM386):** set to a gain of 200; drives an 8 Ω speaker.
- The receiver and preamplifier run on 1.5 V, the LM386 on 9 V, with a common ground.

![Circuit schematic drawn in Proteus](fm-radyo-sema.webp "Circuit schematic (Proteus)")

## From breadboard to PCB

We first built the circuit on a breadboard. The audio stages worked and sound came from the speaker, but it did
not change with RV1 and continued even with the receiver stage disconnected. The receiver was not oscillating.
The breadboard itself was the reason: at high frequencies jumper wires act like small inductors, and loose
contacts add losses.

So we moved the circuit to a single-sided 100 × 70 mm board in KiCad. Since it would be made at home, the traces
(1.2 mm) and pads were made wider than standard.

![Bottom copper layer designed in KiCad](fm-radyo-pcb.webp "Bottom copper layer in KiCad")

## Making the board at home

1. **Toner transfer:** the layout was laser-printed on transfer paper and ironed onto the copper board. Spots
   where the toner did not stick were touched up with a permanent marker.
2. **Etching:** outdoors, with gloves and goggles, in a hydrochloric acid and hydrogen peroxide solution.
3. **Drilling, repair, soldering:** two broken traces (one of them the LM386 ground) were repaired with insulated
   wire and solder and checked with a multimeter.

![Traces transferred onto the copper](fm-radyo-toner.webp "After toner transfer, before etching")

![The board in the etching container](fm-radyo-asindirma.webp "Chemical etching")

## Result

After soldering, RV1 was turned until a clear hiss came from the speaker, showing that the receiver had started
working in super-regenerative mode. Then a station was found with C3 and **FM broadcasts played through the
speaker.** The circuit working on the PCB but not on the breadboard confirmed that the problem was the build, not
the schematic.

![The working board connected to the speaker](fm-radyo-calisiyor.webp "The board connected to the speaker during testing")

## What we learned

- We saw first-hand how breadboards and PCBs differ for high-frequency circuits, including unwanted capacitance and inductance.
- We learned schematic capture, PCB layout, ERC and DRC in KiCad.
- We made a PCB at home for the first time: printing, toner transfer, drilling, etching, repair and soldering.

The full schematic details, component list, Proteus simulations and every fabrication step are in the report.
