---
icon: lucide/workflow
---

# Pipeline guide

## 🎯 Overview

The pipeline has three overarching stages. This section lays out each of them in plain
language: what happens to your data, why, and which settings you can change.

```mermaid
flowchart TD
    A([Raw EEG<br/>RAW files]) --> P

    subgraph P [1. Preprocessing]
        direction TB
        P1["Create session folders"] --> P2["Read, resample, and filter"]
        P2 --> P3["Measure artefacts<br/>per channel"]
        P3 --> P4["Find noisy channels<br/>(>40% noisy epochs)"]
        P4 --> P5["Repair noisy channels<br/>(interpolate from neighbours)"]
        P5 --> P6["Re-reference to the common average"]
        P6 --> P7["Measure artefacts again<br/>on the repaired data"]
        P7 --> P8["Remove noisy<br/>1-second epochs"]
        P8 --> P9["Join clean epochs"]
    end

    P --> W
    P --> N

    subgraph W [2. Power estimates]
        direction TB
        W1["Cut into epochs<br/>(3s, 1s sliding window)"] --> W2[Remove noisy epochs]
        W2 --> W3[Power spectrum]
        W3 --> W4[Power per band<br/>and region]
    end

    subgraph N [3. Connectivity and network metrics]
        direction TB
        N1["Cut into epochs<br/>(3s, 1s sliding window)"] --> N2[Phase Lag Index<br/>per frequency band]
        N2 --> N3[Network metrics]
    end
```

| Stage | Question it answers | Page |
|---|---|---|
| **Preprocessing** | How do I get clean neural data out of a noisy raw recording? | [Preprocessing](preprocessing.md) |
| **Power estimates** | How strong is the brain activity in each frequency band, globally and per brain region? | [Power estimates](power.md) |
| **Connectivity** | How synchronised are the signals of two channels? | [Connectivity](connectivity.md) |
| **Network metrics** | What does the whole pattern of connections look like? | [Network metrics](network-metrics.md) |

## 📖 Terms used throughout

The most important ones are explained here. The [Glossary](../glossary.md) has
more.

**Subject**
:   A participant, in our case a child.

**Session**
:   One recording of a subject: one visit to the lab. There is usually one
    session per wave. This is the unit the pipeline works on, and it is
    identified by pseudocode and wave, e.g. `B00002_10m`.

**Condition**
:   The type of stimulus presented. In the YOUth connectivity task these are
    marked by two trigger codes in the recording: `129` (**NonSocial**) and
    `139` (**Social**).

**Trial**
:   One instance of the task: the stretch of data that follows a trigger
    (60 seconds by default). A trial belongs to one condition.

**Epoch**
:   A piece of the recording of fixed length. Epochs are not tied to the
    task or its conditions. The pipeline cuts the data into epochs twice:
    **1-second** epochs to find artefacts, and **3-second** epochs for calculating power
    and connectivity.

**Artefact**
:   A disturbance in the recording that is not brain activity, such as
    movement, a loose electrode or electrical noise.

**Region of interest (ROI)**
:   A group of nearby channels, e.g. *Frontal* or *Occipital*, analysed together.

**Frequency band**
:   A range of frequencies, such as theta (4–7 Hz).
