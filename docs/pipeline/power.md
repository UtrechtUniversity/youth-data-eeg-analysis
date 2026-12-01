---
icon: lucide/audio-waveform
---

# Power estimates

*Power* is a measure of how strong the brain activity is within a frequency
band, such as theta or alpha. This stage takes the clean data from
preprocessing and reports power per frequency band and per brain region. The
script is `powerEstimates.m`, the settings are in `setOptionsPower.m`.

```mermaid
flowchart TD
    A([Clean data<br/>from preprocessing]) --> B
    B["<b>1. Cut into epochs</b><br/>3s long with<br/>1s sliding window"] --> C
    C["<b>2. Measure artefacts</b><br/>in every epoch"] --> D
    D["<b>3. Remove epochs</b><br/>missing samples;<br/>noisy ones"] --> E
    E["<b>4. Power spectrum</b><br/>per epoch, 1–35 Hz"] --> F
    F["<b>5. Power per band and region</b><br/>per epoch, per condition, overall"] --> G
    G([power_summary.csv])
```

## 🪜 The steps

### 1. Cut into epochs

The clean data is cut into **epochs of 3 seconds**. Consecutive epochs
**overlap by two thirds**, so a new epoch starts every second. The overlap
makes use of as much of the clean data as possible.

### 2–3. Measure artefacts and remove epochs

The artefact measures from [preprocessing](preprocessing.md) are calculated
again, this time for each 3-second epoch, and saved. Epochs with missing
samples (for example where a gap between two stitched files lies) are always
left out. By default no further epochs are removed. If you switch on
`cleanEpochs = 'yes'`, an epoch in which any channel exceeds a limit is
discarded as well. The limits are the same as in preprocessing; we recommend that
you keep them in sync if you change them. You can also require a minimum number of clean
epochs per session (`minEpochs`).

### 4. Power spectrum

For every clean epoch, the signal is split into its frequencies (1 to 35 Hz in
steps of 1 Hz) with a multitaper Fourier transform.

### 5. Power per frequency band and region

The power is added up over the frequencies of each **band**, and over the
channels of each **region of interest**. This is done at three levels:

- **per epoch**: one row for every clean epoch;
- **per condition**: pooled over the epochs of each condition (*NonSocial* and
  *Social*);
- **globally**: pooled over all epochs.

The default frequency bands are:

| Band | Range (Hz) |
|---|---|
| Delta | 1 – 3 |
| Theta | 4 – 7 |
| Alpha | 8 – 12 |
| Beta | 13 – 25 |
| Gamma | 26 – 35 |
| Infant theta | 3 – 6 |
| Infant alpha | 6 – 9 |
| Total | 1 – 35 |

The lowest frequency belongs to the band, the highest does not (delta contains
1 and 2 Hz). The *total* band is used as the denominator for relative power.

The default regions of interest are:

| Region | Channels |
|---|---|
| Frontal | Fp1, Fp2, AF3, AF4, Fz |
| Left frontal | F3, F7, FC5, FC1 |
| Right frontal | F4, F8, FC6, FC2 |
| Central | C3, C4, CP1, CP2, Cz |
| Left parietal | T7, CP5, P7, P3 |
| Right parietal | T8, CP6, P8, P4 |
| Occipital | PO3, PO4, O1, Oz, O2, Pz |

A `Global` region with all channels is always added.

## ⚠️ Absolute or relative power?

!!! warning "Prefer relative power for comparisons"
    Power is **summed** over epochs, channels and frequencies, not averaged.
    This means that **absolute power** (`_abs`) and the total grow with the
    number of epochs, channels and frequencies that were pooled. A session with
    more clean epochs will have a higher absolute power, even with an
    identical signal.

    **Relative power** (`_rel`) is the power in a band divided by the total
    power in the *same* epochs and channels. It does not depend on how many
    were pooled, which makes it suitable for comparisons between conditions,
    sessions and regions. If you use absolute power, always take the number of
    epochs (`nEpochs`) into account.

## ⚙️ Settings you may want to change

| Setting | Default | Meaning |
|---|---|---|
| `OPTIONS.EPOCH.triallength` | 3 | Epoch length (s) |
| `OPTIONS.EPOCH.overlap` | 2/3 | Overlap between epochs |
| `OPTIONS.CLEANEPOCHS.cleanEpochs` | `'no'` | Remove noisy epochs |
| `OPTIONS.FREQUENCY.foi` | 1:35 | Frequencies to calculate (Hz) |
| `OPTIONS.ROIPOWER.ROI` | see above | Regions of interest |
| `OPTIONS.ROIPOWER.freqBands` | see above | Frequency bands |
| `OPTIONS.ROIPOWER.calcMethod` | `'raw'` | `'raw'` or `'log10'` power values |

See [Settings](../settings.md) for the full list.
