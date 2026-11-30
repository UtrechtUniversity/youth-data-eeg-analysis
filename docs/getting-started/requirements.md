# Requirements

## 💻 Software

You do not have to check the toolboxes by hand. After you
[install the pipeline](installation.md), a check script tests your MATLAB
version, the toolboxes and FieldTrip, and tells you what is missing. This list
is here so you know what to ask for if you still need to arrange a licence.

- **MATLAB.** The pipeline was tested on version R2025b. Older versions may not work.
- These **MATLAB toolboxes:**
    - Image Processing Toolbox
    - Optimization Toolbox
    - Signal Processing Toolbox
    - Statistics and Machine Learning Toolbox
- **FieldTrip**, a MATLAB toolbox for EEG analysis. It is included with the
  pipeline (using revision `fcee93fc2`).
- The **Network Community Toolbox** and the **small-world propensity**
  function are included with the pipeline as well. You do not have to install them.

!!! note "Installing MATLAB and its toolboxes"
    Your university or institute usually provides a MATLAB licence. MathWorks
    explains [how to install MATLAB and its toolboxes](https://nl.mathworks.com/help/install/ug/install-products-with-internet-connection.html).
    If you want to download FieldTrip yourself instead of using the included
    copy, see the [FieldTrip download page](https://www.fieldtriptoolbox.org/download/).

## 🗃️ Data

You need raw EEG recordings to process. They are not 
part of the pipeline. If you would like to use data
form the YOUth cohort study, you can request them 
through the [YOUth data request page](https://www.uu.nl/en/research/youth-cohort-study/request-youth-data).

The pipeline reproduces the original work, which analysed the **5-month** and **10-month** waves. 
It has also been tested successfully on the 
**3-year** and **6-year** waves.

!!! warning "Non-YOUth data"
    Feel free to try and process non-YOUth raw files 
    using this pipeline. However, note that the 
    pipeline is tested using data from the YOUth 
    cohort study. Files from other studies or other 
    waves than the ones listed above might make the 
    pipeline stop with an error. See     [Troubleshooting](../troubleshooting.md).

## 🖥️ Computer

There is no special requirement here, but a few things help:

- Plenty of free disk space. Every processing step stores its result per session. Raw EEG recordings can take up a lot of storage.
- Enough memory (RAM) to hold one recording at a time. Generally speaking, the more memory the computer has, the faster the pipeline will be. 
- Parallel processing is optional. It uses MATLAB's Parallel Computing Toolbox and speeds things up on a computer with several processor cores.
