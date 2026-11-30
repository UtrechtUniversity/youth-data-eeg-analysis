---
icon: lucide/filter
---

# Preprocessing

Preprocessing turns a raw recording into clean data. It is the first stage and
the basis of everything that follows. The script is `preprocessingData.m`, the
settings are in `setOptionsPreproc.m`.

Every step is run over **all sessions** before the next step starts, and its
result is saved per session (if you chose to save intermediate steps).

```mermaid
flowchart TD
    A([Raw EEG<br/>.bdf files]) --> B

    B["<b>1. Create session folders</b><br/>one folder per session;<br/>files of one session are stitched together"]
    B --> C

    C["<b>2. Read, resample and filter — pass 1</b><br/>cut around triggers (60 s)<br/>resample to 512 Hz<br/>0.16–70 Hz band-pass,<br/>50 Hz notch<br/>no re-referencing yet"]
    C --> D

    D["<b>3. Measure artefacts — pass 1</b><br/>per channel,<br/>per 1-second epoch:<br/>kurtosis, variance, flatline, amplitude"]
    D --> E

    E{"<b>4. Find noisy channels</b><br/>channel noisy in more than<br/>40% of epochs?"}
    E -->|"more than 3 noisy channels"| X([Session removed])
    E -->|"3 or fewer"| F

    F["<b>5. Read again — pass 2</b><br/>leave out noisy channels<br/>interpolate them from neighbours<br/>re-reference to the common average"]
    F --> G

    G["<b>6. Measure artefacts — pass 2</b><br/>same measures, on the repaired data"]
    G --> H

    H["<b>7. Remove noisy epochs</b><br/>1-second epochs over<br/>any threshold are discarded"]
    H -->|"no clean data left"| X
    H --> I

    I["<b>8. Join clean epochs</b>"]
    I --> J([Clean data<br/>ready for power and connectivity])
```

## 🪜 The steps

### 1. Create session folders

The pipeline looks through `RAW`, makes one folder per session (named
pseudocode and wave, e.g. `B00002_10m`) and writes a small file, `Subject.mat`,
into each. This file keeps track of everything that happens to the session.
Files that belong to the same session are stitched together here. See
[Preparing your folders](../getting-started/folders.md).

### 2. Read, resample and filter (pass 1)

The recording is read in and cut into **trials**: every time the trigger `129`
or `139` appears, a trial of 60 seconds starts. The data is then:

- **resampled** to 512 Hz (this makes the files smaller and the analyses
  faster);
- **high-pass filtered** at 0.16 Hz, which removes slow drifts;
- **low-pass filtered** at 70 Hz, which removes fast noise;
- **notch filtered** at 50 Hz, which removes the noise from the mains
  electricity.

At this point the data is deliberately **not re-referenced**. See [Why two
passes?](#why-two-passes) below.

### 3. Measure artefacts (pass 1)

The data is cut into **1-second epochs**. For each channel and each epoch,
four numbers say how "clean" the signal is:

| Measure | What it detects |
|---|---|
| **Absolute amplitude** | The largest voltage in the epoch. Very high values suggest movement or a loose electrode. |
| **Kurtosis** | How peaked the signal's distribution is. Brief spikes give high values. |
| **Variance** | How much the signal fluctuates. Noisy channels give very high values. |
| **Flatline** | How flat the signal is. A disconnected channel gives high values. |

### 4. Find noisy channels

An epoch counts as **noisy for a channel** if the channel exceeds *any* of the
limits below in that epoch. A channel is **flagged** when more than 40% of
its epochs are noisy.

A session with more than **3** flagged channels is **removed** from the
analysis: too little of the recording is reliable.

| Measure | Default limit |
|---|---|
| Absolute amplitude | 250 µV |
| Kurtosis | 10 |
| Variance | 2000 µV² |
| Flatline | 0.1 |

### 5. Read again without noisy channels (pass 2)

The recording is read in a second time, with the same 
resampling and filtering, but now:

- the flagged channels are **left out** and **replaced** by the average of
  their neighbouring channels (*interpolation*);
- the data is **re-referenced** to the common average 
of all channels.

### 6. Measure artefacts (pass 2)

The artefact measures of step 3 are calculated again, 
now on the repaired, re-referenced data.

### 7. Remove noisy epochs

Every 1-second epoch in which any channel exceeds a limit is **discarded**.
The limits are the same as in step 4 (they can be set separately). A session
with no clean epochs left is removed. You can also require a minimum
number of clean epochs with the `minEpochs` setting.

### 8. Join the clean epochs

The remaining clean epochs are joined back together into longer pieces of
data. Longer pieces are needed to cut 3-second epochs for the next stages.
This step only joins actually continuous data not simply all segments.

### Summary file

At the end, the pipeline writes `SubjectSummary.csv` to the `summary` folder:
one row per session with, among other things, which channels were flagged or
interpolated, how many epochs were kept, and whether and why the session
was removed. See [Outputs](../outputs.md).

## 💡 Why two passes?

!!! info "Design decision"
    **Noisy channels are detected before re-referencing.** An average reference
    subtracts the mean of all channels from every channel. A single very noisy
    channel would add its noise to *all* other channels. Therefore, the first
    pass leaves the data unreferenced, finds the noisy channels, and the second
    pass re-references only after the noisy channels have been replaced.

## ⚙️ Settings you may want to change

| Setting | Default | Meaning |
|---|---|---|
| `OPTIONS.PREPROC.resampleFs` | 512 | New sampling rate (Hz) |
| `OPTIONS.PREPROC.hpfreq` | 0.16 | High-pass cut-off (Hz) |
| `OPTIONS.PREPROC.lpfreq` | 70 | Low-pass cut-off (Hz) |
| `OPTIONS.PREPROC.notchfreq` | 50 | Notch frequency (Hz) |
| `OPTIONS.RMCHANNELS.lims` | see above | Limits that make an epoch noisy for a channel |
| `OPTIONS.RMCHANNELS.maxpercbad` | 40 | % of noisy epochs before a channel is flagged |
| `OPTIONS.RMCHANNELS.maxbadchans` | 3 | Flagged channels before a session is removed |
| `OPTIONS.CLEANED.lims` | see above | Limits that make an epoch get discarded |
| `OPTIONS.CLEANED.minEpochs` | none | Minimum number of clean epochs per session |

All settings are described in [Settings](../settings.md).
