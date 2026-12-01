---
icon: lucide/table
---

# Outputs

## 📊 The summary folder

The results you will analyse are collected in the `summary` folder of your
analysis folder, as one spreadsheet per stage (`.csv`, which Excel, R, SPSS,
Python and others can open).

| File | Contents | One row per |
|---|---|---|
| `SubjectSummary.csv` | Information on each session | session |
| `power_summary.csv` | Power per frequency band | session × condition × region |
| `strength_summary.csv` | Functional connectivity strength | session × condition × region |
| `swp_summary.csv` | Small-world propensity | session × condition × region |
| `qmod_summary.csv` | Q modularity | session × condition × region |
| `clustering_summary.csv` | Clustering coefficient | session × condition × region |
| `pathlength_summary.csv` | Path length and related measures | session × condition × region |
| `bc_summary.csv` | Betweenness centrality | session × condition × region |

The network metric files are also written as `.mat` files (MATLAB format). You
can change this with the `format` setting of each summary
(`'csv'`, `'mat'` or `'both'`).

### `SubjectSummary.csv`

Look here first. It tells you which sessions made it through the pipeline and
how much data they have left. Among its columns:

| Column | Meaning |
|---|---|
| `subjectName`, `pseudo`, `wave` | Who and which wave |
| `testDate`, `testTime` | When the recording was made |
| `nRawFiles`, `nRawFilesUsed` | Number of raw files found and used (more than one when a session was stitched) |
| `removed`, `removedDuring`, `removedReason` | Whether the session was removed, in which step and why |
| `nChannels` | Number of channels |
| `flaggedChannels`, `flatChannels`, `noisyChannels` | Channels flagged (either noisy or flat) |
| `interpolatedChannels` | Channels replaced by interpolation |
| `nEpochsArtefact`, `nCleanEpochsArtefact` | Epochs before and after removing artefacts in preprocessing |
| `nEpochsPower`, `nCleanEpochsPower` | Epochs before and after removing epochs for power (artefact removal is off by default) |
| `nEpochsPLI`, `nCleanEpochsPLI` | Epochs before and after removing epochs for connectivity (artefact removal is off by default) |
| `refElec`, `refMethod` | The reference that was used |

A cell is empty (text) or `NaN` (number) if the session did not reach the step
that fills it.

### `power_summary.csv`

| Column | Meaning |
|---|---|
| `Subject`, `Wave` | Who and which wave |
| `Condition` | `NonSocial`, `Social` or `Global` (all epochs) |
| `nEpochs` | Number of clean epochs pooled in this row |
| `ROI` | Region of interest (including `Global`, all channels) |
| `<band>_abs` | Absolute power in the band |
| `<band>_rel` | Relative power: band power divided by total power |
| `Total` | Total power over all frequencies |

!!! warning "Use relative power, or account for `nEpochs`"
    Absolute power and `Total` are sums, and grow with the number of epochs
    pooled. See [Power estimates](pipeline/power.md#absolute-or-relative-power).

### Network metric files

These files hold one row per session, condition and region, with one column
per frequency band that contains the value of the metric. In the `Condition`
column, `Global` means all epochs; in the `Region` column it means the whole
network (all channels).

## 📁 The session folders

Each session has a folder in `Subjects/`:

```text
Subjects/B00002_10m/
├── Subject.mat       ← everything known about this session
├── preproc/          ← results of the preprocessing steps
├── power/            ← results of the power steps
└── netmet/           ← results of the connectivity and network metrics steps
```

`Subject.mat` stores the metadata, the paths to all results, and the exact
settings used for each step. If the settings are not what you thought, this
is where to look.

The result files are named `<session>_<step>.mat`, e.g.
`B00002_10m_CLEANED.mat`. They are MATLAB files that you can open in MATLAB by
double-clicking them.

### Removed sessions

A session that fails a step is moved to `Subjects/removed/`. Inside its
`Subject.mat`, the fields `removedDuring` and `removedReason` say where and why it was removed.
The same information is in `SubjectSummary.csv`, and MATLAB prints it in the
command window when it happens.
