---
icon: lucide/square-function
---

# Function index

The functions of the pipeline: first those that carry out the steps, then the
helpers they use. Each entry is generated
from the documentation inside the code, so it is always up to date with the
version it was built from. You normally do not call these functions yourself:
the stage scripts do it, using the [settings](../settings.md).

In the entries, `cfg` is a group of settings (the `OPTIONS.<STEP>` block of the
settings files) and *Args* lists what you can put in it.

## 🏗️ Setting up an analysis

### `createNewAnalysis`

::: createNewAnalysis


### `createSubjectFolders`

::: createSubjectFolders


### `getSubjectRange`

::: getSubjectRange


### `trialfunYOUthConnectivity`

::: trialfunYOUthConnectivity


## 🧹 Preprocessing

### `preprocResample`

::: preprocResample


### `createArtefactStruct`

::: createArtefactStruct


### `removeChannels`

::: removeChannels


### `cleanData`

::: cleanData


### `appendFieldtripData`

::: appendFieldtripData


## 🔋 Power estimates

### `redefineTrialLength`

::: redefineTrialLength


### `calculateFrequency`

::: calculateFrequency


### `extractROIPower`

::: extractROIPower


## 🕸️ Connectivity and network metrics

### `calculatePLI`

::: calculatePLI


### `calculateStrength`

::: calculateStrength


### `calculateSWP`

::: calculateSWP


### `calculateQModularity`

::: calculateQModularity


### `calculateClusteringWs`

::: calculateClusteringWs


### `calculatePathlengthWs`

::: calculatePathlengthWs


### `calculateBetweennessCentrality`

::: calculateBetweennessCentrality


## 📊 Summaries

### `collectSubjectSummary`

::: collectSubjectSummary


### `collectPowerSummary`

::: collectPowerSummary


### `collectNetmetSummary`

::: collectNetmetSummary

## 🧰 Helper functions

Functions that the steps above use behind the scenes, in alphabetical order. They load and save the data of a session, keep the summary up to date, and so on.

### `check4Data`

::: check4Data

### `checkChannels`

::: checkChannels

### `createBipolarLayout`

::: createBipolarLayout

### `createNewLog`

::: createNewLog

### `createSetPaths`

::: createSetPaths

### `createSubjectResults`

::: createSubjectResults

### `defaultLikeValue`

::: defaultLikeValue

### `filterEEGData`

::: filterEEGData

### `findCleanTrials`

::: findCleanTrials

### `ft_read_event`

::: ft_read_event

### `getLayoutType`

::: getLayoutType

### `getNEOChannels`

::: getNEOChannels

### `matchRawFiles`

::: matchRawFiles

### `multiSquareform`

::: multiSquareform

### `nanSquareform`

::: nanSquareform

### `normalizeW`

::: normalizeW

### `orderSubjectFields`

::: orderSubjectFields

### `PLI`

::: PLI

### `printPercDone`

::: printPercDone

### `readOutDateAndTimeBdf`

::: readOutDateAndTimeBdf

### `readRawFileInfo`

::: readRawFileInfo

### `reconcileSubjectFields`

::: reconcileSubjectFields

### `reconcileSummaryArray`

::: reconcileSummaryArray

### `removingSubjects`

::: removingSubjects

### `resolveConditionLabel`

::: resolveConditionLabel

### `saveData`

::: saveData

### `showTrialAmount`

::: showTrialAmount

### `stripSummaryOnlyFields`

::: stripSummaryOnlyFields

### `syncSubjectSummary`

::: syncSubjectSummary

### `updateSubjectSummary`

::: updateSubjectSummary

## 📜 Scripts

The stage scripts in four variants (see [Pipeline map](pipeline-map.md#variants-of-the-scripts)) and the settings templates. These are scripts, not functions, so they have no *Args* and *Returns*.

### `preprocessingData_standard`

::: preprocessingData_standard

### `preprocessingData_parfor`

::: preprocessingData_parfor

### `preprocessingData_withoutSave`

::: preprocessingData_withoutSave

### `preprocessingData_parfor_withoutSave`

::: preprocessingData_parfor_withoutSave

### `powerEstimates_standard`

::: powerEstimates_standard

### `powerEstimates_parfor`

::: powerEstimates_parfor

### `powerEstimates_withoutSave`

::: powerEstimates_withoutSave

### `powerEstimates_parfor_withoutSave`

::: powerEstimates_parfor_withoutSave

### `networkMetrics_standard`

::: networkMetrics_standard

### `networkMetrics_parfor`

::: networkMetrics_parfor

### `networkMetrics_withoutSave`

::: networkMetrics_withoutSave

### `networkMetrics_parfor_withoutSave`

::: networkMetrics_parfor_withoutSave

### `setOptions_preproc`

::: setOptions_preproc

### `setOptions_power`

::: setOptions_power

### `setOptions_netmet`

::: setOptions_netmet
