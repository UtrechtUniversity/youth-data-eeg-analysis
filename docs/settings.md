---
icon: lucide/sliders-horizontal
---

# Settings

Every analysis folder contains three settings files. The defaults reproduce the
original analysis, so you only have to change something if your research
question asks for it.

| File | Controls |
|---|---|
| `setOptionsPreproc.m` | [Preprocessing](pipeline/preprocessing.md) |
| `setOptionsPower.m` | [Power estimates](pipeline/power.md) |
| `setOptionsNetmet.m` | [Connectivity](pipeline/connectivity.md) and [network metrics](pipeline/network-metrics.md) |
| `setPaths.m` | Where files are stored (normally leave as is) |

## 🛠️ How to change a setting

1. In MATLAB, type `edit setOptionsPreproc` (or one of the other file names)
   in the command window, or double-click the file in the *Current Folder*
   panel. Make sure you are in your **analysis folder**.
2. Find the setting. Each line looks something like this:

    ```matlab
    OPTIONS.PREPROC.resampleFs = 512;   % [ number ]: New sampling rate in Hz; ...
    ```

3. Change the value **to the right of the `=`** and save the file.
4. Run the pipeline step again. The step reads its settings when it starts.

The text after `%` is a comment that explains the setting. It begins with a
tag that shows which kind of value is expected:

| Tag | Meaning | Example |
|---|---|---|
| `'string'` | Text between quotes | `'yes'` |
| `[ number ]` | A number, or several numbers in square brackets | `[129 139]` |
| `{ cell }` | A list of items in curly braces | `{'EEG'}` |
| `struct` | A group of related settings, defined just above | OPTIONS is itself a struct |

!!! warning "Keep the quotes and the semicolon"
    Write `'yes'`, not `yes`, and keep the `;` at the end of the line.
    Mistakes here are the most common cause of errors after editing.

!!! tip "One analysis folder per set of settings"
    The settings files stay in the analysis folder as a record of what was done.
    If you change settings and want to compare results, create a **new analysis
    folder** (see [Your first run](getting-started/first-run.md)) rather than
    overwrite the old results.

## 🔗 Settings that are shared by several steps

Some values must be the same in more than one place, otherwise results of
different stages are not comparable. The settings files point this out in
their comments.

| What | Where | Keep in sync with |
|---|---|---|
| Epoch length and overlap | `setOptionsPower.m` (`EPOCH`) | `setOptionsNetmet.m` (`PLICONNECTIVITY`) |
| Frequency bands | `setOptionsPower.m` (`freqBands`) | `setOptionsNetmet.m` (`freqBands`) |
| Artefact limits for epochs | `setOptionsPreproc.m` (`CLEANED`) | `setOptionsNetmet.m` (`epochLims`) and `setOptionsPower.m` (`CLEANEPOCHS`) |
| Regions of interest | `setOptionsPower.m` (`ROI`) | `setOptionsNetmet.m` (`ROI`) |

## ⭐ Commonly changed settings

### Preprocessing

| Setting | Default | What it does |
|---|---|---|
| `OPTIONS.saveData` | `'yes'` | Keep results of every step per session |
| `OPTIONS.CREATEFOLDERS.stitchFiles` | `'yes'` | Treat files with the same pseudocode and wave as parts of one session. `'no'` makes a new session for each file. |
| `OPTIONS.CREATEFOLDERS.maxGap` | 7 days | Parts of a session further apart than this are dropped |
| `OPTIONS.PREPROC.resampleFs` | 512 | Sampling rate after resampling (Hz) |
| `OPTIONS.PREPROC.hpfreq`, `lpfreq`, `notchfreq` | 0.16, 70, 50 | Filter cut-offs (Hz) |
| `OPTIONS.RMCHANNELS.lims` | see [Preprocessing](pipeline/preprocessing.md) | Limits that make an epoch noisy |
| `OPTIONS.RMCHANNELS.maxpercbad` | 40 | % noisy epochs before a channel is flagged |
| `OPTIONS.RMCHANNELS.maxbadchans` | 3 | Flagged channels before a session is removed |
| `OPTIONS.CLEANED.lims` | see [Preprocessing](pipeline/preprocessing.md) | Limits for discarding an epoch |
| `OPTIONS.CLEANED.minEpochs` | none | Minimum required number of clean epochs per session |

### Power

| Setting | Default | What it does |
|---|---|---|
| `OPTIONS.EPOCH.triallength` / `overlap` | 3 s / 2/3 | Epoch length and overlap |
| `OPTIONS.CLEANEPOCHS.cleanEpochs` | `'yes'` | Remove noisy epochs |
| `OPTIONS.CLEANEPOCHS.minEpochs` | none | Minimum required number of clean epochs per session |
| `OPTIONS.FREQUENCY.foi` | 1:35 | Frequencies calculated (Hz) |
| `OPTIONS.ROIPOWER.freqBands` | see [Power](pipeline/power.md) | Frequency bands |
| `OPTIONS.ROIPOWER.ROI` | see [Power](pipeline/power.md) | Regions of interest |
| `OPTIONS.ROIPOWER.calcMethod` | `'raw'` | `'raw'` or `'log10'` power |

### Connectivity and network metrics

| Setting | Default | What it does |
|---|---|---|
| `OPTIONS.PLICONNECTIVITY.freqBands` | see [Connectivity](pipeline/connectivity.md) | Frequency bands |
| `OPTIONS.PLICONNECTIVITY.cleanEpochs` | `'no'` | Remove noisy epochs (off by default, unlike for the power estimates) |
| `OPTIONS.<METRIC>.conditions` | `[129 139]` | Trigger codes reported separately |
| `OPTIONS.<METRIC>.computeGlobal` / `computeROI` | `'yes'` | Whole network and/or per region |

`<METRIC>` is one of `STRENGTH`, `SWP`, `QMOD`, `CLUSTERING`, `PATHLENGTH`
and `BC`.

## 🚫 Settings you should normally leave as is

Settings named `pathsFcn`, `inputName`, `outputName`, `artefactData`,
`spctrmfield` and similar control how the steps hand data to each other. They
are already consistent with each other. Change them only if you know why.

## 📋 The full list

Every setting is explained in the comment next to it in the settings files.
The function reference lists the settings of each step as well. See the
[function index](reference/function-index.md).
