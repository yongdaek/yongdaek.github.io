---
title: "Cyber-Physical Systems and Physical AI Security"
subtitle: "Overview (2013-2026)"
date: 2025-01-03
type: page
---

Since 2013, my group has studied how physical-world inputs can take control of cyber-physical systems: drones, vehicles, medical devices, fire alarms, power grids, and now learned robot controllers.

## Research Showcase
{{< youtube 2y8KGhf71LI >}}
*A video archive of our cyber-physical systems security demos — drones, autonomous vehicles, sensors, and medical devices.*

## Insights and Motivations

* **I1. Every CPS and Physical AI system is a sensing-and-actuation system, and its sensing channel cannot be firewalled.** A sensor must stay open to the physical world to do its job. Lidars are exposed by design, a smoke detector cannot be shielded without blinding it to smoke, and active sensors broadcast exactly what an attacker needs to imitate.
* **I2. There are many ways into a sensor.** Its output is affected both by the quantity it is meant to measure (light into a lidar or a drop sensor, GNSS signals into a receiver) and by side channels (acoustic resonance in a MEMS gyroscope, EMI on sensor wires and buses). Active sensors can additionally be spoofed and saturated. The sensing chain (transducer, amplifier, filter, AD converter) is complex and analog, and our SoK showed how many ways it can be shaped from outside.
* **I3. The core of these systems is the closed loop.** Between the AD converter and the actuator sit estimation, planning, and control: complex algorithms designed for natural noise and accidental faults, not for adversaries. They amplify injected errors and turn them into actuation, and the loop feeds the result back to the sensors.
* **I4. The algorithms themselves have bugs, and fail-safes are designed largely by hand.** Hand-tuned thresholds and heuristic recovery modes behave predictably, so an attacker can stay just inside what the system considers normal or turn a fail-safe into a lever.
* **I5. Attacking a CPS or Physical AI system means understanding its perception and its control well enough to craft physical inputs that steer actuation.** The same understanding is what makes defense and counter-drone capability possible.
* **I6. Physical AI replaces hand-tuned yet mathematically provable control with an ML black box.** Traditional controllers come with stability guarantees, although those guarantees hold only under assumptions an attacker can violate, and an attack on them can be traced step by step: through the PID terms in Rocking Drones, the sampling jitter in Un-Rocking, the fail-safe logic in our hardness study. A learned policy offers neither guarantees nor such a trace. When it fails, under attack or not, it is hard to tell why, to reproduce the cause, or to fix it. Explainability is what separates Physical AI from traditional CPS.

## Taxonomy

Each attack targets one stage of the sensing-and-actuation loop, much as an attack on a body can target its senses, its nerves, its brain, or its reflexes. Rocking Drones attacks a drone's semicircular canals; Paralyzing Drones cuts its nerves.

*Physical world → Sensing → Amplification → Filter → AD conversion → Estimation → Planning / Control → Actuation → Physical world*

| Stage of the loop | In a body | Our work |
|---|---|---|
| Sensing (analog chain) | Senses: vestibular system, eyes, ears | Ghost Talk, Rocking Drones, Illusion and Dazzle, This Ain't Your Dose, Sampling Race, The System That Cried Wolf, Tractor Beam, GPS Spoofing in Phasor Measurement |
| AD conversion and sensor bus | Nerves | Un-Rocking Drones (sampling jitter), Paralyzing Drones (I2C/SPI bus) |
| Estimation and control | Cerebellum and brain | Re-Rocking Drones |
| Fail-safes | Reflexes | Tractor Beam, GPS Spoofing in Phasor Measurement, Physical Sensor Attack Hardness |
| Planning | Judgment | Branch-Level Fault Localization |
| Systematization and defense | | SoK, Lightbox, UnRocker |

## Research Overview

We group our work by application below.

### Foundations

#### SoK: A Minimalist Approach to Formalizing Analog Sensor Security (IEEE S&P 2020)

This SoK models a sensor as a cascade of transfer functions and an attack as injected noise along that cascade. Attacks enter before or after the transducer, and a small set of shaping steps (saturation, intermodulation, envelope detection, aliasing, and filtering) brings out-of-band signals into the band the system uses. Most published attacks are chains of fewer than five such steps, and attacks that share a chain behave alike across sensor types. Because an attack needs every step of its chain, a defense that blocks known steps at design time blocks whole classes of attacks. The model also predicted attacks that had not yet been demonstrated.

#### A Systematic Study of Physical Sensor Attack Hardness (IEEE S&P 2024)

Developers often skip countermeasures because they believe sensor attacks are impractical. We quantified the hardness of 12 well-known sensor attacks by identifying their prerequisites (vehicle type, sensor configuration, software version, flight mode, parameters, environment) and measuring how often they hold in 30,059 real-world flight logs. Fail-safe logic turned out to be a main root cause: we found design flaws in the fail-safes of ArduPilot and PX4, and fixing them prevented crashes.

**Impact:** The findings were disclosed to the ArduPilot and PX4 developers, and the RVProber framework and data were released.

### Drones

#### Rocking Drones with Intentional Sound Noise on Gyroscopic Sensors (USENIX Security 2015)

Sound at a MEMS gyroscope's resonant frequency makes it report false angular velocity. Whether the drone falls depends on the system behind the sensor: the flight software trusted raw gyroscope values without checking or filtering them, and its PID controller turned the oscillation into large rotor commands. One of our two target drones crashed in every trial, while the other was unaffected. This paper started our acoustic series (Un-Rocking, Paralyzing, Re-Rocking).

**Impact:** DARPA's [FIRE program](https://www.darpa.mil/research/programs/faithful-integrated-reverse-engineering-and-exploitation) (Faithful Integrated Reverse-engineering and Exploitation) targets cyber-physical vulnerabilities that arise from the composition of hardware, software, and physical components, none of which may be vulnerable on its own. At its 2023 Proposers Day, DARPA presented [crashing a quadcopter with sound](https://thedebrief.org/pentagon-launches-classified-program-to-reverse-engineer-and-exploit-emerging-tech-and-cyber-physical-systems/) as the representative example of such a vulnerability. Sandia National Laboratories also studied [directed acoustic energy](https://www.osti.gov/biblio/1670875), including explosive acoustic impulses, as a counter-UAS approach that attacks the MEMS gyroscopes and accelerometers in a drone's IMU (SAND reports, 2019–2020).

**Media:** [New York Daily](http://www.nydailynews.com/news/world/south-korea-study-proves-sound-waves-disable-drones-article-1.2318227), [Discover Magazine](http://blogs.discovermagazine.com/drone360/2015/08/05/sound-can-knock-drones-out-of-the-air/#.VgCk2iC8PRZ), [Defense Systems](https://defensesystems.com/Articles/2015/08/10/KAIST-researchers-take-out-drones-with-sound.aspx), [Techworm](http://www.techworm.net/2015/08/drone-hack-blasting-a-sound-at-a-drone-can-knock-it-out-of-the-air.html), [Slashdot](http://tech.slashdot.org/story/15/08/05/1224237/sounds-can-knock-drones-out-of-the-sky), [Network World](http://www.networkworld.com/article/2957033/sounds-can-knock-drones-out-of-the-sky.html), [Gizmodo](http://gizmodo.com/simple-soundwaves-can-knock-a-drone-out-of-the-sky-1722240688)

#### Un-Rocking Drones: Foundations of Acoustic Injection Attacks and Recovery Thereof (NDSS 2023)

Resonance alone does not crash a drone: in software-in-the-loop simulation most drones kept flying, while every hardware-in-the-loop run crashed. The difference is sampling jitter. Timing irregularities from the RTOS, mismatched driver and control rates, and imprecise clocks spread the aliased resonance into the 0–5 Hz band that the control logic responds to, so the low-pass filter no longer protects it. We used this understanding to recover benign sensor values with a denoising autoencoder (UnRocker), without supplementary sensors.

**Impact:** [UnRocker](https://github.com/SysSec-KAIST/UnRocker) is open source.

#### Paralyzing Drones via EMI Signal Injection on Sensory Communication Channels (NDSS 2023)

Instead of attacking each sensor, we injected EMI into the I2C/SPI bus that carries every IMU reading to the flight controller. The controller trusts the bus, applies no filtering to the values, and its estimator and feedback loop amplify the corruption, so the drone loses attitude control within a single control cycle, faster than detection or recovery can react. Because the attack depends on the flight controller board rather than on the sensors, one frequency can affect every drone that uses the same board.

#### Re-Rocking Drones: Systematic Discovery of AM Signals Inducing Control Failure in UAVs (NDSS 2027)

A single resonant tone, as in Rocking Drones, only injects noise. Re-Rocking uses amplitude modulation so that the envelope, which survives filtering and sampling, becomes the value the estimator and controller actually see. This turns acoustic injection from noise into a crafted input, and lets us systematically search for AM signals that make the flight controller flip or drift.

#### Tractor Beam: Safe-hijacking of Consumer Drones with Adaptive GPS Spoofing (ACM TOPS 2019)

GPS spoofing failed against real consumer drones because they switch to fail-safe modes when GPS looks wrong. We analyzed these fail-safes, classified consumer drones by how they behave during and after a GPS error, and designed adaptive spoofing for each type. The fail-safe built for accidental GPS loss becomes the lever: an operator can push an intruding drone out of a protected area without crashing it near people.

**Media:** [Electronics Weekly](https://www.electronicsweekly.com/news/research-news/tractor-beam-hijacks-drones-gps-spoofing-2019-07/)

#### Security Analysis of FHSS-type Drone Controller (WISA 2015)

The hopping sequence of a popular FrSky FHSS drone controller repeats every 141 hops, so about 1.4 seconds of monitoring reveals the full pattern and enables targeted jamming at far lower power than wideband jamming.

#### GyrosFinger: Fingerprinting Drones for Location Tracking Based on the Outputs of MEMS Gyroscopes (ACM TOPS 2018)

Manufacturing imperfections in MEMS gyroscopes give each drone a unique fingerprint that can be used to identify and track it.

### Autonomous Vehicles and Robots

#### Illusion and Dazzle: Adversarial Optical Channel Exploits against Lidars for Automotive Applications (CHES 2017)

An automotive lidar measures distance by timing its own laser pulses, so it cannot tell a real echo from an attacker's copy. Using the lidar's fixed pulse timing and its wide receiving angle, we created fake points closer than the attacker (spoofing) and blinded whole sectors of the field of view with intense infrared light (saturation) against Velodyne's VLP-16.

#### Branch-Level Fault Localization in ADS Planning via Temporal Coverage Analysis (ISSTA 2026)

Planning modules in autonomous driving run complex rule-based logic over hundreds of frames in a closed loop, and a fault may cause a visible failure only many frames later. We localize faults not only by which branch is involved but also by when it became fault-relevant, using temporal coverage analysis.

### Medical Devices

#### Ghost Talk: Mitigating EMI Signal Injection Attacks against Analog Sensors (IEEE S&P 2013)

My first sensor attack paper. We showed that intentional low-power EMI couples into analog sensor wires that act as antennas. Amplitude-modulated signals are demodulated by nonlinear components in the sensing path and arrive as forged in-band readings. We injected bogus audio into microphones and, on implantable cardiac devices, inhibited pacing and induced defibrillation shocks, because the device interprets the injected signal as cardiac activity. This work led me to KAIST's electrical engineering department to continue sensor security research with EE students.

**Media:** [The Register](https://www.theregister.com/2013/11/01/analog_sensors_hack/)

#### This Ain't Your Dose: Sensor Spoofing Attack on Medical Infusion Pump (USENIX WOOT 2016)

An infusion pump counts drops with an infrared drop sensor. Saturating the sensor hides real drops, and injected light creates fake ones. The pump's firmware detected drops only from relative changes in the sensor output and had no check for external light, so by mixing saturation and fake drops within the limits of its alarms we caused both over-infusion and under-infusion.

#### Sampling Race: Bypassing Timing-Based Analog Active Sensor Spoofing Detection on Analog-Digital Systems (USENIX WOOT 2016)

PyCRA detects spoofing of active sensors by randomly switching the emitter off and checking whether a signal still arrives. A digital system, however, observes the signal only at its sampling moments, so the defense reduces to a race of sampling rates. With a low-cost microcontroller we reacted to the challenge before the victim's next sample and bypassed PyCRA on an unmodified medical drop counter.

### Critical Infrastructure

#### The System That Cried Wolf: Sensor Security Analysis of Wide-area Smoke Detectors for Critical Infrastructure (ACM TOPS 2020)

Optical beam smoke detectors protect airports, auditoriums, and other large spaces. Saturating the receiver looks like smoke and raises a false alarm, while light pulses synchronized to the detector's own can hide a real fire. The alarm network amplifies the effect: on conventional wiring, one detector's alarm activates the whole zone. We surveyed 16 products from eight manufacturers, proposed treating abnormally strong signals as security events, and called on standards bodies to revisit detector and wiring design.

#### Revisiting GPS Spoofing in Phasor Measurement: Real-World Exploitation and Practical Detection in Power Grids (ACM TOPS 2025)

Prior work assumed that arbitrary GPS time manipulation would disrupt grid operations. Under IEEE C37.118, however, such manipulation drives the receiver into holdover and marks the synchrophasors invalid. With KEPCO and Hydro-Québec, we showed that a real attack must take over the GPS signal seamlessly and shift time slowly enough to stay inside what the receiver considers normal, and that such drift can eventually cause a false protection trip. We proposed a detection method inside the protection relay that uses the physics of real faults, which change phase abruptly rather than gradually.

**Impact:** KEPCO deployed network-based time synchronization as an alternative to GPS for its synchrophasor system ([IEEE Power and Energy Magazine 2025](https://doi.org/10.1109/MPE.2024.3430888)).

#### Lightbox: Sensor Attack Detection for Photoelectric Sensors via Spectrum Fingerprinting (ACM TOPS 2023)

A defender knows its own light source; an attacker does not. Same-model light sources differ in spectrum because of manufacturing variability, so Lightbox uses the received spectrum as a fingerprint and detects saturation and spoofing attacks, including an attacker who combines multiple light sources to imitate the authentic one.

### IoT and Embedded Systems

#### FirmAE: Towards Large-Scale Emulation of IoT Firmware for Dynamic Analysis (ACSAC 2020) / Enabling the Large-Scale Emulation of Internet of Things Firmware With Heuristic Workarounds (IEEE Security & Privacy 2021)

FirmAE emulates IoT firmware at scale by systematizing heuristic workarounds ("arbitrations") for the mismatches between real devices and emulated environments, and then analyzes the emulated web services dynamically. The IEEE Security & Privacy article gives an accessible overview.

**Impact:** CVE-2018-19986, CVE-2018-19987, CVE-2018-19988, CVE-2018-19989, CVE-2018-19990, CVE-2018-20114, CVE-2019-11399, CVE-2019-11400, CVE-2019-20082, CVE-2019-20084, CVE-2019-6258. [FirmAE](https://github.com/pr0v3rbs/FirmAE) is open source.

#### Dissecting Customized Protocols: Automatic Analysis for Customized Protocols based on IEEE 802.15.4 (WiSec 2016) 🏆 Best Paper Award

Many IoT devices layer proprietary protocols on top of IEEE 802.15.4. WASp automatically analyzes such customized protocols without specifications or source code.

#### Are There Wireless Hidden Cameras Spying on Me? (ACSAC 2022)

SCamF, built with Samsung Research, uses a smartphone to detect wireless spy cameras from encrypted Wi-Fi traffic, verify that a camera is actually recording the user, and locate it.

### Future Directions

Physical AI replaces hand-tuned yet mathematically provable control with an ML black box and loses the explainability that let us trace attacks in a traditional CPS, yet it still sits inside the same sensing-and-actuation loop. We are extending our work from crafting the values a hand-written controller sees to crafting the inputs that matter to end-to-end learned policies, and to understanding why such policies fail.
