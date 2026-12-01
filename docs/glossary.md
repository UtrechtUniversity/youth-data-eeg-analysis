---
icon: lucide/book-a
---

# Glossary

## Alpha, beta, gamma, delta, theta

Names for frequency bands of brain activity. See [Frequency bands](pipeline/power.md).

## Artefact

A disturbance in the recording that does not come from the brain, such as
movement, a loose electrode or electrical noise.

## Band-pass filter

A filter that keeps the frequencies within a range and removes the rest.

## BDF

The file format of BioSemi EEG systems (`.bdf`) in which YOUth stores its
recordings.

## Channel

One electrode and its signal.

## Clean epoch

An epoch that is kept for analysis. In preprocessing this means no channel exceeds an artefact limit. In the power and connectivity steps it means no missing samples, and also no channel above an artefact limit if `cleanEpochs` is `'yes'` (off by default).

## Condition

The type of stimulus. In this pipeline: `129` = *NonSocial*,
`139` = *Social*.

## Connectivity

How closely the signals of two channels are coupled. See [Connectivity](pipeline/connectivity.md).

## Epoch

A piece of the recording of fixed length. Epochs are not tied to the task
or its conditions. The pipeline uses **1-second** epochs to find
artefacts, and **3-second** epochs for power and connectivity. The
3-second epochs overlap by two thirds, so a new one starts every second.

## FieldTrip

A MATLAB toolbox for EEG analysis, included with the pipeline.

## Flagged channel

A channel that is noisy in too many epochs. It is replaced by interpolation.

## Flatline

An artefact measure for how flat a signal is. A flat channel is usually
disconnected.

## Interpolation

Replacing a noisy channel by the average of its neighbouring channels.

## Kurtosis

An artefact measure for how peaked the distribution of the signal is. High
values suggest sudden spikes.

## Network metric

One measure that summarises the pattern of connections between all
channels. See [Network metrics](pipeline/network-metrics.md).

## Notch filter

A filter that removes a single frequency, here the 50 Hz mains noise.

## PLI (Phase Lag Index)

A measure of connectivity that is based on consistent timing differences
between two signals, and ignores perfectly synchronous coupling.

## Power

How strong the brain activity within a frequency band is.

## Pseudocode

The code of a child in the YOUth database, e.g. `B00002`.

## Reference, re-referencing

EEG measures voltage *relative to* something. The *reference* is that
something. Re-referencing to the average of all channels subtracts the
mean of all channels from each channel.

## Region of interest (ROI)

A group of nearby channels that is analysed together.

## Relative power

Power in a band divided by the total power. Prefer it over absolute power
for comparisons.

## Resampling

Changing the sampling rate, the number of measurements per second.

## Segment

A segment is just a piece of the recording, which is what an *epoch* is.

## Session

One recording of a subject: one visit to the lab, usually one per wave.
The pipeline works on sessions, and identifies each by pseudocode and wave,
e.g. `B00002_10m`. The names of some files and folders still say
"subject" for what is a session here: `Subjects/`, `Subject.mat` and
`SubjectSummary.csv`.

## Subject

A participant, in our case a child. A subject can have several sessions,
one per wave.

## Trial

One instance of the task: the stretch of data that follows a trigger
(60 seconds by default). Not to be confused with an *epoch*, which is not
tied to the task.

## Trigger

A marker in the recording that shows when a stimulus started.

## Wave

One measurement round of the YOUth cohort, at a specific age (e.g. `5m` is 5
months, `3y` is 3 years).
