---
icon: lucide/map
---

# Pipeline map

The three stage scripts (`preprocessingData`, `powerEstimates` and
`networkMetrics`) call one function per step. Each function reads its input
from the session folder, does its work and saves its result there.
The diagram shows which function runs in which step. The exception is
`calculatePLI`: it also reads the recording, cuts it into epochs and removes
noisy epochs itself, by calling the functions listed in its box.

```mermaid
graph TD
    classDef script fill:#4a90d9,stroke:#2c5f8a,color:#fff,stroke-width:2px
    classDef step fill:#50b86c,stroke:#2d7a42,color:#fff
    classDef helper fill:#e8a838,stroke:#b07818,color:#fff

    subgraph pre [preprocessingData]
        direction TB
        P0["preprocessingData"]:::script
        P1["createSubjectFolders"]:::step
        P2["preprocResample"]:::step
        P3["createArtefactStruct"]:::step
        P4["removeChannels"]:::step
        P5["cleanData"]:::step
        P6["appendFieldtripData"]:::step
        P0 --> P1 --> P2 --> P3 --> P4 --> P2b["preprocResample<br/><small>pass 2</small>"]:::step --> P3b["createArtefactStruct<br/><small>pass 2</small>"]:::step --> P5 --> P6
    end

    subgraph pow [powerEstimates]
        direction TB
        W0["powerEstimates"]:::script
        W1["redefineTrialLength"]:::step
        W2["createArtefactStruct"]:::step
        W3["cleanData"]:::step
        W4["calculateFrequency"]:::step
        W5["extractROIPower"]:::step
        W6["collectPowerSummary"]:::step
        W0 --> W1 --> W2 --> W3 --> W4 --> W5 --> W6
    end

    subgraph net [networkMetrics]
        direction TB
        N0["networkMetrics"]:::script
        N1["calculatePLI<br/><small>calls preprocResample,<br/>redefineTrialLength,<br/>createArtefactStruct and<br/>findCleanTrials itself</small>"]:::step
        N2["calculateStrength"]:::step
        N3["calculateSWP"]:::step
        N4["calculateQModularity"]:::step
        N5["calculateClusteringWs"]:::step
        N6["calculatePathlengthWs"]:::step
        N7["calculateBetweennessCentrality"]:::step
        N8["collectNetmetSummary"]:::step
        N0 --> N1 --> N2 --> N3 --> N4 --> N5 --> N6 --> N7 --> N8
    end

    pre --> pow
    pre --> net
```

After most steps, the scripts also call `syncSubjectSummary` (keeps
`SubjectSummary.mat` up to date) and, when a session fails, `removingSubjects`
(moves it to `Subjects/removed`). At the end of each stage,
`collectSubjectSummary` writes `SubjectSummary.csv`.

## 🔀 Variants of the scripts

When you create an analysis folder, you choose one of four variants of each
stage script. They do the same, but differ in how they run:

| Variant | Parallel | Saves each step |
|---|---|---|
| `standard` | no | yes |
| `parfor` | yes | yes |
| `withoutSave` | no | no (one pass per session) |
| `parfor_withoutSave` | yes | no (one pass per session) |

The chosen variant is copied into your analysis folder as
`preprocessingData.m`, `powerEstimates.m` and `networkMetrics.m`.
