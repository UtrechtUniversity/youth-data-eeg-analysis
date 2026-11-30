---
icon: lucide/life-buoy
---

# Troubleshooting

!!! tip "Before you look further"
    Most problems come from one of four causes: MATLAB was not started from
    the pipeline folder, the script was run all at once instead of section by
    section, a setting was edited with a typo, or unexpected files are in
    `RAW`. Check these first.

## 🔧 Before the analysis

### `verify.m` reports a missing toolbox

Install the toolbox named in the message (MATLAB: **Home → Add-Ons → Get
Add-Ons**) or ask your IT department. Your MATLAB licence must include it.
See [Requirements](getting-started/requirements.md).

### `verify.m` warns that the MATLAB version might be too old

The pipeline was tested on R2025b. It may work on older versions, but this is
not guaranteed. Update MATLAB if you can.

### MATLAB says a function or script cannot be found

MATLAB does not know where the pipeline is. Make sure you:

1. started in the pipeline folder, and opened `main_script.m` from there;
2. ran the section *Create folder structure* of `main_script.m` first, which
   adds the pipeline's folders to MATLAB's search path.

## ▶️ Running the pipeline

### The script stops with errors when I press Run

Do not run `main_script.m` as a whole. Run it **section by section**, and wait
for each section to finish. See [Your first run](getting-started/first-run.md).

### An error right after creating the analysis folder

Run the section *Set paths* (`setPaths`) after *Create folder structure*. If you
opened MATLAB again later, `cd` into your analysis folder first (inside
`Analyses/`), and run `setPaths`.

### The pipeline finds no sessions, or the wrong ones

- The `RAW` folder must contain the wave folders directly, with a folder per
  child inside them (see [Preparing your folders](getting-started/folders.md)).
- Child folders must start with a `B`, as set in
  `OPTIONS.CREATEFOLDERS.folderPattern`.
- File names must follow the pattern `B00002_10m.bdf`: pseudocode, an
  underscore, the wave.

### The pipeline stops on files from other waves or studies

The pipeline was written for the 5-month and 10-month YOUth waves and tested on
the 3-year and 6-year waves. Other recordings may differ in channels or
triggers. Remove them from `RAW`, or let us know (see
[Contributing](contributing/index.md)).

### A session is missing from the results

The session was **removed** during one of the steps. Look in
`SubjectSummary.csv`: the columns `removedDuring` and `removedReason` tell you
the step and the reason. Common reasons:

| Reason | What to do |
|---|---|
| No trials found | The recording has no triggers `129`/`139`, or is shorter than a trial. Check the recording. |
| Too many flagged channels | The recording is too noisy. This is working as intended. You can relax `maxbadchans` or `maxpercbad`, but think about whether the data is then still reliable. |
| No clean epochs left | All data exceeded an artefact limit, or fewer clean epochs than `minEpochs` remained. |
| An error message | See the message. The session can be run again after the cause is fixed. |

### I want to redo a step

Set `overwrite = 'yes'` for that step in the settings, and run the step again.
Sessions that were **removed** are in `Subjects/removed/` and are not included
in later steps.

### It is too slow

- Try *parallel processing* (you choose this when creating the analysis folder).
- Try on a few sessions first.
- The PLI calculation is the slowest step. It is kept by default
  (`overwrite = 'no'`), so you do not have to recalculate it.

## 📈 Results

### Absolute power differs strongly between sessions

Absolute power is summed over epochs, so sessions with more clean epochs have
higher values. Use relative power (`_rel`), or account for `nEpochs`. See
[Power estimates](pipeline/power.md#absolute-or-relative-power).

### Values are `NaN`

A value is `NaN` when it could not be calculated, for example because a
session did not reach the step, a region has too few channels left after noisy
channels were removed, or there were no epochs in that condition.

## 🆘 Still stuck?

[Open an issue](https://github.com/UtrechtUniversity/youth-data-eeg-analysis/issues)
on GitHub. Say which version of the pipeline you use, what you did, and what
MATLAB printed (copy the complete red error message).
