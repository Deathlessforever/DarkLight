# DL–ORI–SUN–001 — Low-Cost Sun-Sensor Calibration for CubeSat Attitude Estimation

**DARK LIGHT research log:** 007  
**Date:** 2027-01-01  
**Status:** Literature survey and proposed low-cost bench prototype  
**Area:** Spacecraft guidance, navigation and control · Optical instrumentation  
**Continuity:** A hardware-oriented extension of ORIENT-001. It studies one Sun-direction measurement source; it does not replace TRIAD or establish a complete attitude system. It is distinct from EBSR/EVSSA event-camera research.

## 1. Question / problem

Can a simple four-photodiode quadrant sensor estimate the direction of a bright source accurately and repeatably enough to demonstrate the calibration principles used in a coarse spacecraft Sun sensor?

The first target is a safe indoor demonstrator using an LED, not a flight-qualified instrument. Measure angular error, repeatability, usable field of view, saturation and sensitivity to ambient light.

## 2. Established knowledge versus open questions

### Verified science

- NASA describes Sun sensors as instruments that estimate the Sun direction in a spacecraft body frame. A single Sun vector does not determine full three-axis attitude; at least one additional independent reference (for example, a star or Earth-nadir vector) is required.
- NASA's 2026 State-of-the-Art Small Spacecraft Technology report describes cosine detectors, quadrant photodiode detectors, digital Sun sensors and Sun cameras. A quadrant sensor uses a 2×2 photodiode arrangement behind an aperture; relative photocurrents encode the incoming light direction. NASA notes that albedo and glint can perturb some sensor types.
- Anger et al. (2026), *Advances in Space Research*, evaluated affordable open-source analog and digital CubeSat Sun sensors. The paper reports better than 5° precision over a 100° field of view for its analog prototype and better than 0.5° over 36° for its digital prototype. These are the authors' results for their hardware and test procedure, not expected DARK LIGHT performance.
- Willis, Tubbal and Raad (2026), *IEEE Journal on Miniaturization for Air and Space Systems*, report a low-cost analog fine Sun sensor tested with square and plus-shaped apertures. Their abstract reports approximately 2° agreement relative to magnetometer-based attitude measurements and a half-field-of-view of about 56°. This is not an absolute ground-truth accuracy statement.

### Open questions for DARK LIGHT

- Can a low-cost four-photodiode assembly produce a stable, monotonic two-axis response indoors?
- Which aperture height and opening shape trade sensitivity against field of view?
- How much error comes from detector mismatch, ADC nonlinearity, temperature, LED geometry and ambient light?
- Does a calibration map generalise after the sensor is remounted?
- What happens when one photodiode is shaded or saturated?

The cited studies demonstrate feasible architectures; they do not establish performance for a student-built sensor.

## 3. Evidence and source links

1. **NASA — 5.2.7 Sun Sensors, 2026 State-of-the-Art of Small Spacecraft Technology.** 2026 edition; online report updated May 2026; accessed 2027-01-01. Explains sensor types and limitations.  
   https://www.nasa.gov/smallsat-institute/sst-soa/guidance-navigation-and-control/

2. **Anger, M. et al. (2026), “Qualification of Affordable Open-Source Analog and Digital Sun Sensors for CubeSats,” *Advances in Space Research*, 77(6), 7352–7372.** Early online: 29 January 2026; published: 15 March 2026. DOI: 10.1016/j.asr.2026.01.083. The Aalto University repository identifies it as peer-reviewed and provides the version of record under CC BY.  
   https://doi.org/10.1016/j.asr.2026.01.083  
   https://research.aalto.fi/en/publications/qualification-of-affordable-open-source-analog-and-digital-sun-se/

3. **Willis, R., Tubbal, F. & Raad, R. (2026), “Design and Experimental Evaluation of a Fine Sun Sensor for CubeSats,” *IEEE Journal on Miniaturization for Air and Space Systems*, 7(4), 402–410.** Published online: 3 August 2026; issue: December 2026. DOI: 10.1109/JMASS.2026.3719754.  
   https://doi.org/10.1109/JMASS.2026.3719754

4. **NASA NTRS — “Micro Sun Sensor for Spacecraft,” document 20110016550.** NASA Tech Brief publication date: 1 January 2004; record acquired: 25 August 2013. Describes a multiple-pinhole camera and centroid-based Sun-angle calculation.  
   https://ntrs.nasa.gov/citations/20110016550

## 4. Practical prototype path

**Working title:** ORIENT-SUN — Four-Quadrant Photodiode Demonstrator.

### Phase A — Safe indoor bench prototype
- Arrange four photodiodes in a 2×2 quadrant around a small central aperture.
- Read each detector with a microcontroller ADC; use identical, documented resistor networks and retain raw ADC counts.
- Use a low-voltage LED lamp or flashlight as the moving bright target in a dim indoor room. Do not use the Sun as the test source.
- Mount the sensor on an angle-marked turntable/protractor fixture. Record readings across a predeclared angle range, with repeats and more than one source distance.

### Phase B — Calibration
For channel values (I_1, I_2, I_3, I_4), calculate normalised left-right and top-bottom difference signals, for example:

```text
x_norm = (I_right - I_left) / (I_right + I_left + epsilon)
y_norm = (I_top - I_bottom) / (I_top + I_bottom + epsilon)
```

Fit a calibration map from the two signals to known fixture angles. Hold back some angles for validation. Report angular RMSE, median absolute error, maximum error, repeatability, valid field of view and saturation/invalid-sample rate. Compare calibrated and uncalibrated estimates. This normalisation is a proposed feature, not an assumption of linear response; the mapping must be measured.

### Phase C — ORIENT-001 integration
After calibration, feed the measured body-frame Sun vector into the existing ORIENT-001 reference-vector simulation. A second independent reference is still required for a full three-axis attitude estimate.

## 5. Estimated cost and skills

**Estimated one-off parts budget: ₹500–₹1,000**, assuming the laptop is already available. This is a planning estimate, not a live supplier quote.

| Material | Planning estimate |
|---|---:|
| Four silicon photodiodes (e.g. BPW34-class) | ₹160–₹320 |
| ESP32 development board or equivalent ADC board | ₹250–₹400 |
| Resistors, breadboard and jumper wires | ₹80–₹150 |
| Opaque mask / enclosure materials | ₹0–₹80 |
| **Estimated total** | **₹490–₹950** |

Skills: basic circuits, ADC sampling, Python plotting, calibration/regression, angle measurement and uncertainty reporting. If no microcontroller is available, start with a software-only calibration simulator.

## 6. Risks, limitations and safety

- **Eye safety:** Never look directly at the Sun through a sensor, aperture, lens or optical instrument. Do not use direct sunlight for the first test; use a low-voltage LED indoors.
- **Electrical safety:** Keep the prototype low-voltage and current-limited. No improvised high-voltage circuits.
- **Measurement limits:** Photodiode mismatch, ADC noise/nonlinearity and temperature drift can bias results. Bright sources can saturate the detector.
- **Optical limits:** Reflections, diffuse light, aperture misalignment and finite LED size affect angle readings. A nearby flashlight is not a collimated Sun simulator.
- **Attitude limits:** One Sun vector cannot uniquely determine three-axis attitude.
- **Space qualification:** An indoor demonstration does not establish vacuum compatibility, radiation tolerance, thermal stability, launch survivability or flight readiness.

## 7. Next concrete step

Before buying parts, create a Python calibration notebook with a synthetic 2×2 quadrant response. Define a grid of azimuth/elevation angles, add independent channel offsets and noise, and evaluate the normalisation and calibration-map workflow. Then prepare a low-voltage circuit diagram and bill of materials.

**First measurable milestone:** a reproducible calibration plan reporting angular error on held-out test angles. No physical prototype or measurement is claimed in this log.

## Research integrity statement

This is a literature survey and proposed bench experiment. The published accuracy figures belong to the cited research teams. DARK LIGHT has not built, calibrated or tested this proposed sensor, and no original accuracy or flight-performance result is claimed.
