---
icon: lucide/share-2
---

# Connectivity (PLI)

*Functional connectivity* describes how closely the signals of two channels
are coupled. This pipeline measures it with the **Phase Lag Index (PLI)**, for
every pair of channels, every epoch and every frequency band. The result
is the starting point of all the [network metrics](network-metrics.md).

The first part of `networkMetrics.m` calculates the PLI. The settings are in
`setOptionsNetmet.m`, under *PLI connectivity options*.

## ❓ What is the PLI?

Brain rhythms are waves that rise and fall. If two brain areas communicate,
their waves tend to keep a **consistent timing difference** (a *phase
difference*): one is reliably a little ahead of the other.

The PLI looks at that timing difference across a whole epoch:

- **0** means there is no consistent timing relationship between the two channels.
- **1** means there is a nearly perfectly consistent timing difference between the two channels.

The PLI ignores pairs of signals that are perfectly in sync (zero timing
difference). Such coupling is usually caused by two electrodes picking up the
same source rather than by communication between areas, which makes the PLI
less sensitive to this kind of artefact than other measures.

## 🪜 The steps

1. **Cut into epochs.** The clean data is cut into the same 3-second,
   overlapping epochs as for the [power estimates](power.md). Epochs with
   missing samples (for example where a gap between two stitched files lies)
   are always left out. By default no further epochs are removed. If you
   switch on `cleanEpochs`, an epoch in which any channel exceeds an artefact
   limit is discarded for all frequency bands (the limits are the same as for
   the power estimates).
2. **Filter per band.** The signal is band-pass filtered for each frequency
   band separately, so the phases that are compared belong to that band.
3. **Calculate the PLI** for every channel pair, epoch and band. This gives a
   *channel × channel* connectivity matrix per epoch and band.

!!! info "Why are the raw files read again?"
    To filter in narrow frequency bands, the pipeline needs continuous data.
    It therefore reads the raw recording again, applies the same
    preprocessing as in the second pass of [preprocessing](preprocessing.md),
    and then keeps only the epochs that were found clean.

## 🎚️ Frequency bands

The default bands are the same as for the power estimates:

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

You can add, remove or rename bands in 
`setOptionsNetmet.m`. If you do, we recommend that 
you keep them the same in `setOptionsPower.m` so that 
power and connectivity results can be compared.

## ⚙️ Settings you may want to change

| Setting | Default | Meaning |
|---|---|---|
| `OPTIONS.PLICONNECTIVITY.freqBands` | see above | Frequency bands |
| `OPTIONS.PLICONNECTIVITY.triallength` | 3 | Epoch length (s) |
| `OPTIONS.PLICONNECTIVITY.overlap` | 2/3 | Overlap between epochs |
| `OPTIONS.PLICONNECTIVITY.cleanEpochs` | `'no'` | Remove noisy epochs (off by default, unlike for the power estimates) |
| `OPTIONS.PLICONNECTIVITY.lims` | see [Preprocessing](preprocessing.md) | Artefact limits for epochs |
| `OPTIONS.PLICONNECTIVITY.minEpochs` | none | Minimum number of clean epochs |
| `OPTIONS.PLICONNECTIVITY.overwrite` | `'no'` | Recalculate an existing PLI file |

!!! tip "Calculating the PLI takes time"
    It is one of the slowest steps of the pipeline. By default an existing result is
    kept (`overwrite = 'no'`), so you can rerun the network metrics without
    recalculating it.
