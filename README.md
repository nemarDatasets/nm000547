[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000547-blue)](https://doi.org/10.82901/nemar.nm000547)

# Dataset of: "Wearable and wireless time-domain near-infrared spectroscopy system for brain and muscle hemodynamic monitoring"

Source: doi:10.5281/zenodo.14785479 (CC-BY-4.0). Authors: Michele Lacerenza, Mauro Buttafava, Marco Renna, Alberto Dalla Mora, Lorenzo Spinelli, Franco Zappa, Antonio Pifferi, Alessandro Torricelli, Alberto Tosi, Davide Contini. Authors: the Zenodo record (doi:10.5281/zenodo.14785479) lists a single creator given only as the surname 'Dalla Mora'; the full author list in order is taken from the article whose figure data the record holds (doi:10.1364/boe.403327, Crossref).
References: https://doi.org/10.1364/boe.403327

Per-subject hemodynamic time courses published as the figure data of a wearable time-domain NIRS article: outdoor bike riding (Fig. 9) and regional saturation (Fig. 8), three subjects each.

This BIDS-NIRS conversion holds 6 recording(s) from 6 participant label(s). Dataset type: derivative.

## What the data are
- Sheet Fig.9 (caption: 'Report of the outdoor bike riding protocol'): HbO2 and HHb change in uM, 1 s steps, subjects 1-3 -> sub-bike01..03, labels HbO/HbR.
- Sheet Fig8 (caption: 'Each column of the grid plot is referred to one volunteer and shows saturation behavior of the three investigated regions'): head StO2 (%) as the data channel; arm StO2 and SpO2 as aux channels -> sub-sat01..03.

## Measurement site of the sub-bike recordings (added in 1.0.3)
The sub-bike01..03 recordings (sheet Fig.9) are muscle, not brain, measurements: the article abstract describes "outdoor bike riding (vastus lateralis muscle monitoring)" (details: `code/receipts/2026-12-23_bike-muscle-site.md`). `participants.tsv` gives the site of every participant (`measurement_site`).

## What was changed in conversion
- Spreadsheet columns converted to SNIRF; values unchanged.
- Rows without a time or head value are not copied.

## Not stated by the source (left n/a, NaN or nominal)
- Whether the Fig. 8 and Fig. 9 subjects are the same people (subject labels are kept separate).
- Wavelengths: probe/wavelengths is [0, 0], a placeholder required by readers.
- Optode positions (NaN).

## Reading the files
sub-bike files (HbO/HbR) open with mne.io.read_raw_snirf. sub-sat files hold StO2, which released MNE (1.13.2) cannot open; mne-python PR #14608 reads it as misc.

## Ethics
Ethics statement, verbatim from PMC full text PMC7587270 (doi:10.1364/boe.403327, the article whose figure data this record holds), Methods:

> All subjects included in these measurements cooperated voluntarily and previously provided written informed consent to the procedures of the study, which was approved by the Ethics Committee of Politecnico di Milano.
