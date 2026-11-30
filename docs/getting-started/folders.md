# Preparing your folders

## 📥 Raw data

Put the (YOUth) data files in the `RAW` folder inside the pipeline folder and
**keep the folder structure you received**. The pipeline expects one folder
per wave, and inside it one folder per child, for example:

```text
RAW/
├── 5m/
│   ├── B00001/
│   │   └── B00001_5m.bdf
│   └── B00002/
│       └── B00002_5m.bdf
└── 10m/
    └── B00002/
        └── B00002_10m.bdf
```

- The folder names `5m`, `10m` and so on are the **waves**.
- Child folders start with a `B` followed by a number (the pseudocode).
- A session is identified by its pseudocode **and** wave, e.g. `B00002_10m`.
  The same child in two waves is treated as two sessions.

!!! note "Recordings split over several files"
    Sometimes a session was interrupted and continued in a second file. The
    pipeline recognises files with the same pseudocode and wave as parts of one
    session and stitches them together, if the files fit together (same
    sampling rate and channels, and close enough in time). Parts that do not
    fit are left out and noted for the session (see [Outputs](../outputs.md)). If you prefer that 
    each file was treated separately, this stitching feature can be turned off. The settings for this 
    are in [Settings](../settings.md).

## 📦 What the pipeline creates

The first section of `main_script.m` creates a new **analysis folder** inside
`Analyses/`, named after today's date (and an optional label you can choose):

```text
Analyses/
└── 20260929_mylabel/
    ├── config/
    ├── Subjects/
    │   ├── removed/
    │   ├── B00001_5m/
    │   └── B00002_10m/
    ├── summary/                 ← the spreadsheets you will analyse
    ├── log.txt
    ├── setPaths.m               ← where things are stored
    ├── setOptionsPreproc.m      ← settings, preprocessing
    ├── setOptionsPower.m        ← settings, power estimates
    ├── setOptionsNetmet.m       ← settings, network metrics
    ├── preprocessingData.m      ← the preprocessing script
    ├── powerEstimates.m         ← the power script
    └── networkMetrics.m         ← the network metrics script
```

Every analysis gets its own copy of the settings and scripts. That is
intentional: an analysis folder records exactly which settings produced its
results, so you can always go back to see what you did. To try other
settings, create a new analysis folder (or run the `main_script.m` again with a different label).

Each session gets a folder inside `Subjects/` that holds the result of every
step for that session. Sessions that fail a step (for example because their
recording has too many noisy channels) are moved to `Subjects/removed/`. See
[Outputs](../outputs.md) for the details.
