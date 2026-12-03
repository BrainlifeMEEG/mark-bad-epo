<h1 align="center">Mark Bad Channels and Segments in Epoched MEG/EEG Data</h1>

<p align="center">
  Marks bad channels and annotates bad time segments by hand in MNE-Python epoched MEG/EEG data, saving the updated epochs.
</p>

<p align="center">
  <a href="https://github.com/brainlife/abcd-spec"><img src="https://img.shields.io/badge/ABCD_Spec-v1.1-green.svg" alt="ABCD Spec v1.1"></a>
  <a href="https://doi.org/10.25663/brainlife.app.815"><img src="https://img.shields.io/badge/Brainlife-brainlife.app.815-blue.svg" alt="Run on brainlife.io"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-lightgrey.svg" alt="License"></a>
</p>

## At a glance

<!-- brainlife-app:begin (generated from the App manifest; edit the manifest, not this block) -->

> **Marks bad channels and annotates bad time segments by hand in MNE-Python epoched MEG/EEG data, saving the updated epochs.**

Reads epochs with `mne.read_epochs`, appends the channel names listed in `bads` to `epo.info['bads']` and, if `annotations` is given, parses that multiline text (one `onset, duration, description[, channels]` entry per line) into an `mne.Annotations` object that replaces any annotations already on the epochs (`epo.set_annotations()`). Use it to record manual QC decisions before later processing. Channels marked bad are excluded from downstream analysis. MNE treats an annotation as a bad segment only if its description starts with `bad` (e.g. `bad_movement`); annotations with any other description are stored with the epochs as plain labels and discard nothing.

| | |
|---|---|
| **Inputs** | `neuro/meeg/mne/epochs` |
| **Outputs** | `neuro/meeg/mne/epochs` |
| **Container** | `brainlife/mne:1.2.1` |
| **Resources** | 1 CPU · 20 GB memory · 2 h walltime |
| **Run it** | [doi.org/10.25663/brainlife.app.815](https://doi.org/10.25663/brainlife.app.815) |

#### Inputs

| Input | Datatype | Required | Description |
|---|---|---|---|
| `mne` | `neuro/meeg/mne/epochs` | yes | Epoched MEG/EEG data (MNE epochs FIF) to mark bad channels and segments in. |

#### Outputs

| Output | Datatype | Description |
|---|---|---|
| `out_dir` | `neuro/meeg/mne/epochs` (tag `bads_marked`) | The input epochs with updated `info['bads']` and annotations (`meg-epo.fif`). |

<details>
<summary><b>Parameters</b> (2)</summary>

| Parameter | Type | Default | Description |
|---|---|---|---|
| `bads` | string | required (blank = skip) | Comma-separated channel names to append to `epo.info['bads']` (e.g. `"MEG2422,MEG2321"`). Blank: no channel is marked. |
| `annotations` | string (multiline) | required (blank = skip) | Annotations, one per line: `onset, duration, description[, channel, ...]`; a description starting with `bad` (e.g. `bad_movement`) marks a bad segment. Blank: annotations are left unchanged. |

</details>

<!-- brainlife-app:end -->

## Running the App

### On brainlife.io

Open the App at [doi.org/10.25663/brainlife.app.815](https://doi.org/10.25663/brainlife.app.815), choose the epochs (`neuro/meeg/mne/epochs`) from your project as the `mne` input, optionally set `bads` and `annotations`, and press **Execute**. The updated epochs are saved to your project as `neuro/meeg/mne/epochs` (tag `bads_marked`).

### Locally

You need [Singularity/Apptainer](https://apptainer.org/) (the App runs in `brainlife/mne:1.2.1`).

1. Clone this repository:

   ```bash
   git clone --recurse-submodules --branch v1.0 https://github.com/BrainlifeMEEG/mark-bad-epo.git
   cd mark-bad-epo
   ```

2. Create `config.json` with the path to your epochs and the parameters (both parameters are strings; leave one as `""` to skip it, but keep the key):

   ```json
   {
       "mne": "/path/to/sub-01_task-example_epo.fif",
       "bads": "MEG2422,MEG2321",
       "annotations": "2, 2, bad_segment"
   }
   ```

3. Run the App:

   ```bash
   ./main
   ```

## Configuration Parameters

Besides the required input `mne` (see Inputs above), `config.json` holds two parameters. Both keys must be present; an empty string `""` skips the corresponding step.

| key | type | default | description |
|---|---|---|---|
| `bads` | string | required (blank = skip) | Comma-separated channel names to append to `epo.info['bads']` (e.g. `"MEG2422,MEG2321"`); a JSON list of names (e.g. `["MEG2422", "MEG2321"]`) is also accepted. Leading/trailing spaces and empty entries are stripped. Every name must exist in the epochs. Blank: no channel is marked. |
| `annotations` | string (multiline) | required (blank = skip) | Multiline text describing annotations, one per line: `onset, duration, description[, channel1, channel2, ...]` (onset and duration in seconds). Channels listed after the description must exist in the epochs. MNE treats only descriptions starting with `bad` (e.g. `bad_movement`) as bad segments; other descriptions are stored as plain labels. Parsed into an `mne.Annotations` object and applied with `epo.set_annotations()`, which replaces any annotations already present on the input. Blank: annotations are left unchanged. |

Example `annotations` value:

```
2, 2, bad_segment
5, 2, bad_movement, MEG2422, MEG2321
```

This describes two bad segments (both descriptions start with `bad`): `bad_segment` starting at 2 s with a duration of 2 s (all channels), and `bad_movement` starting at 5 s with a duration of 2 s, restricted to channels `MEG2422` and `MEG2321`.

## Technical Details

- **Bad channels**: `bads` is a comma-separated string (split on `,`) or a list of names; each name is stripped of surrounding spaces, checked against the channel names of the epochs and appended to `epo.info['bads']`.
- **Annotations**: each line of `annotations` is split on `,`, `;` or `-` into `onset, duration, description[, channels...]`, then assembled into a single `mne.Annotations` object that replaces any annotations already present on the input epochs. Channels listed on a line are checked against the channel names of the epochs.
- **Invalid parameters**: if `bads` has an unsupported type, or a channel named in `bads` or `annotations` is not in the epochs, the App writes a `warning` entry to `product.json`, prints the message and stops with exit status 1 without writing the output.
- The epochs are written with `epo.save` to `out_dir/meg-epo.fif`.

## Limitations

- Because `-` is also a separator, descriptions or channel names containing a hyphen are split apart.

## Citing

If you use this App, please cite it, the software it builds on and brainlife.io:

- Mark Bad Channels and Segments in Epoched MEG/EEG Data. brainlife.io App. [doi:10.25663/brainlife.app.815](https://doi.org/10.25663/brainlife.app.815)
- Gramfort A, et al. MEG and EEG data analysis with MNE-Python. Front Neurosci 7(267):1-13 (2013). [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
- Hayashi S, Caron BA, Heinsfeld AS, et al. brainlife.io: a decentralized and open-source cloud platform to support neuroscience research. *Nature Methods* 21:809–813 (2024). [doi:10.1038/s41592-024-02237-2](https://doi.org/10.1038/s41592-024-02237-2)
- Avesani P, McPherson B, Hayashi S, et al. The open diffusion data derivatives, brain data upcycling via integrated publishing of derivatives and reproducible open cloud services. *Scientific Data* 6:69 (2019). [doi:10.1038/s41597-019-0073-y](https://doi.org/10.1038/s41597-019-0073-y)

## Authors

- Maximilien Chaumon (https://github.com/dnacombo)

**Contributors**

- Kami Salibayeva (https://github.com/KSalibay)

## Funding

[![Wellcome-226486/Z/22/Z](https://img.shields.io/badge/Wellcome-226486%2FZ%2F22%2FZ-purple.svg)](https://wellcome.org/)
[![NIH-NINDS-U24NS140384](https://img.shields.io/badge/NIH_NINDS-U24NS140384-green.svg)](https://reporter.nih.gov/project-details/11261037)
[![NIH-NINDS-UM1NS132207](https://img.shields.io/badge/NIH_NINDS-UM1NS132207-green.svg)](https://reporter.nih.gov/project-details/11411328)
[![NIH-NIBIB-R01EB029272](https://img.shields.io/badge/NIH_NIBIB-R01EB029272-green.svg)](https://reporter.nih.gov/project-details/10262925)
[![NIH-NIBIB-R01EB030896](https://img.shields.io/badge/NIH_NIBIB-R01EB030896-green.svg)](https://reporter.nih.gov/project-details/10428625)
[![NIH-NIMH-R01MH126699](https://img.shields.io/badge/NIH_NIMH-R01MH126699-green.svg)](https://reporter.nih.gov/project-details/10460628)
[![NIH-NIDCD-R01DC020088](https://img.shields.io/badge/NIH_NIDCD-R01DC020088-green.svg)](https://reporter.nih.gov/project-details/11140284)
[![NSF-BCS-1734853](https://img.shields.io/badge/NSF_BCS-1734853-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1734853)
[![NSF-BCS-2203524](https://img.shields.io/badge/NSF_BCS-2203524-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2203524)
[![NSF-IIS-1636893](https://img.shields.io/badge/NSF_IIS-1636893-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1636893)
[![NSF-OAC-2148729](https://img.shields.io/badge/NSF_OAC-2148729-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2148729)
[![NSF-IIS-1912270](https://img.shields.io/badge/NSF_IIS-1912270-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1912270)
[![NSF-IIS-2148700](https://img.shields.io/badge/NSF_IIS-2148700-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2148700)
[![NSF-OAC-1916518](https://img.shields.io/badge/NSF_OAC-1916518-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1916518)
[![ANR-20-NEUC-0004](https://img.shields.io/badge/ANR-20--NEUC--0004-orange.svg)](https://anr.fr/Project-ANR-20-NEUC-0004/)

<sub>brainlife.io, which runs this App, is publicly funded by Wellcome, the U.S. National Institutes of Health and the U.S. National Science Foundation; acknowledging that support helps keep it running. These Apps were also supported by the French Agence Nationale de la Recherche (ANR-20-NEUC-0004).</sub>

## License

Copyright (c) 2020 brainlife. Licensed under the MIT License, see [LICENSE](LICENSE).
