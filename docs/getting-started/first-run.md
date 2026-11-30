# Your first run

The whole pipeline is run from one script, `main_script.m`. 
It is divided into **sections**, and you run them one 
at a time unless you are okay with using the default settings.

!!! warning "Run section by section, not all at once"
    Press **Run Section** (or ++ctrl+enter++ on Windows and Linux,
    ++cmd+return++ on Mac) for one section, wait until it has finished, and
    then run the next. Running the whole script in one go
    might make MATLAB stop with errors.

!!! warning "Always start in the pipeline folder"
    Start MATLAB from the pipeline folder (the one that contains
    `main_script.m`) and run the script from there.

## 📜 The sections of `main_script.m`

### 1. Clear the workspace

Resets MATLAB so that nothing left over from earlier work interferes.

### 2. Create the folder structure

Finds the pipeline folder, adds it to MATLAB's search path and creates a new
**analysis folder** (see [Preparing your folders](folders.md)). You can set:

| Setting | Meaning |
|---|---|
| `makefolders` | `1` creates a new analysis folder. Use `0` to continue in an analysis folder that already exists. |
| `label` | Text added to the analysis folder name, e.g. `"pilot"` gives `Analyses/20260929_pilot`. |
| `overwrite` | Whether to replace the scripts of an earlier analysis (with the same name). |

Two pop-up questions appear:

- **Use parallel processing?** Answer *yes* to process several sessions at
  the same time. This is faster but harder to follow if something goes wrong,
  so *no* is a good choice for a first run.
- **Save intermediate steps?** Answer *yes* to keep the result of every step
  per session. This uses more disk space, but lets you redo one step
  without redoing the earlier ones and lets you inspect each step.

When this section ends, MATLAB's current folder is the new analysis folder.

### 3. Set paths

Runs `setPaths`, which tells the pipeline where everything is stored. The
defaults are fine for nearly everyone. If you have to change them, open the
file with `edit setPaths.m` or by clicking on it in the MATLAB file browser.

### 4. Set options (optional)

The settings for every step are in `setOptionsPreproc.m`,
`setOptionsPower.m` and `setOptionsNetmet.m`. If the defaults suit your
analysis you can skip editing these. Otherwise see [Settings](../settings.md) to find
out what to change.

### 5. Preprocessing

Runs `preprocessingData`, which cleans the 
recordings. Always do this first unless you are 
redoing the later steps of a previous analysis.
See [Preprocessing](../pipeline/preprocessing.md).

### 6. Power estimates

Runs `powerEstimates`. See [Power estimates](../pipeline/power.md).

### 7. Network connectivity metrics

Runs `networkMetrics`. See [Connectivity](../pipeline/connectivity.md) and
[Network metrics](../pipeline/network-metrics.md).

## 🔁 Within a script

`preprocessingData`, `powerEstimates` and `networkMetrics` are themselves
divided into sections, one per step. Normally, every step runs through **all sessions**
before the next step starts, and a step can be run again on its own. While a
step runs, MATLAB prints its progress to the command window.

If a session fails a step, the pipeline notes the reason, moves the session to
`Subjects/removed/` and carries on with the others. Afterwards, check
`SubjectSummary.csv` to see which sessions were removed and why. The
[Outputs](../outputs.md) page explains where to find this.

## 🧪 Trying it out on a few sessions

Test your settings on a few sessions before running all of them.
Put only a few recordings in `RAW`, and start a new analysis folder for
the test and move the rest of the data back afterwards.
