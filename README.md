# TBM ROP Results Explorer — Figure 21 interface

This version uses the layout and colour palette from the supplied manuscript's Figure 21: a navy application sidebar, input and model-selection panels, the TBM illustration, a prominent stored ROP card, a SHAP panel and a measured-versus-predicted scatter plot. The numerical source is unchanged.

## Run the application

Extract the package, then open `index.html` in a recent Chrome, Chromium, Edge or Firefox browser. It is self-contained and works offline; no web server, Python installation or internet access is required. The file embeds all data and the two display images.

- **Input Parameters:** enter the five values, or choose **Load Sample**. After modifying input values, click **Find stored result**. An exact input match is required; unmatched or out-of-range values are rejected and return no ROP.
- **Model Selection:** choose any of the five models. The stored ROP, absolute error, measured-versus-predicted plot and metrics update using original archived output values.
- **Analytics:** change the train/test subset in the scatter plot. **Models** opens original performance metrics and current-sample model comparison.
- **Data:** inspect/filter the 151 observations and load any row. **Reports** or **Download CSV** downloads the original archive. **Settings** changes display precision only.
- **SHAP:** the figure is the manuscript's static NGBoost summary image, not a recalculation or a sample-specific explanation. No numerical SHAP outputs were supplied.

### Scope

This is an executable **results-verification interface**, not a trained-model predictor. Only original, stored outputs are retrieved, for exact matches to the 151 archived observations. The program does not train, refit, approximate, interpolate or generate new model predictions. No fitted estimators, preprocessing objects, predictive distributions or numerical SHAP data were supplied. This interface cannot estimate ROP for unseen inputs. It does not fully substitute for an executable general-purpose machine learning predictor requested by a reviewer. The data ranges displayed are observed ranges, not approved operational bounds.

## Reproducible example

The default is sample 2 (testing subset), using NGBoost.

| Parameter | Value |
|---|---:|
| UCS (MPa) | 199.3103 |
| BTS (MPa) | 9.3310 |
| BI | 55.1622 |
| DPW (m) | 1.6 |
| Alpha (degrees) | 21 |

Stored prediction: **1.9992804763441778 m/h** (displayed as 1.9993 m/h at default precision). Measured ROP: 2.1153 m/h. Absolute error: approximately 0.1160 m/h. Change Alpha to 90 (outside the archive range), or change it to 22 (inside the range but no exact match): neither action returns an ROP value. These tests are stored-result retrieval tests, not demonstrations of new inference.

## Data and files

- `index.html`: self-contained GUI, with embedded data and images.
- `index.template.html`: editable interface source template. `build_gui.py` inserts the supplied data and display assets to regenerate the self-contained HTML.
- `archive.json` and `archived_predictions.csv`: original 151 records (121 train, 30 test), source SHA-256 identities, 755 unmodified predictions and all reported metrics. The data archive is byte-identical to the previous verified archive.
- `example_input.json`: machine-readable example.
- `verify_archive.py`: Python 3.10+ standard-library verification of all 755 values, split assignments, 50 reported performance indicators and the embedded data. `r²` denotes squared Pearson correlation. The calculated squared-error efficiency is separately reported as NSE.
- `verify_gui_logic.js`: Node.js 18+ dependency-free test of the actual interface's lookup, model/split selection, sample browser, precision and input-validation logic, using DOM stubs.
- `ui_test.py`: optional real-browser smoke test (requires Playwright and Chromium). It is provided for execution by the authors/reviewer; it has not been run successfully in the preparation environment because a browser binary was unavailable.
- `build_data.py`: optional read-only extraction from the original author-supplied workbooks; requires `openpyxl`. `requirements.txt` lists this optional dependency. No model training occurs.
- `assets/tbm_photo.jpg`: the TBM picture extracted from author-supplied Figure 21 solely as an interface illustration. This package does not independently establish its photographic provenance.
- `assets/shap_from_manuscript.png`: the static summary beeswarm image extracted from Figure 19 of the supplied manuscript. The underlying SHAP numerical values were not supplied and have not been independently verified by this package.

To verify: `python verify_archive.py` and `node verify_gui_logic.js`. The initial archive was extracted from `Result only.xlsx` and `TBM data.xlsx`; `Result only(1).xlsx` was subsequently verified to have the exact same SHA-256 digest as the first results workbook. To regenerate the GUI, run `python build_gui.py`.

To run the optional browser smoke test on a machine with Playwright, install it and its Chromium browser, then execute `python ui_test.py`. If using an installed Chromium binary, set `CHROMIUM_PATH` to its path. This script checks actual browser interactions and saves the real application screenshot on successful completion.

## Public dissemination

This package is a private review/release candidate. The original TBM data and figures are from the authors' supplied research materials. Confirm the right to redistribute all third-party data and illustration assets before public upload. Do not describe this archive as a released trained-model inference program.

## Repository layout

The root `index.html` runs directly after download and is self-contained.
Download and extract `TBM_Figure21_Aligned_GUI_Package.zip` for the complete
editable source, including the `assets/` directory, `build_gui.py`,
`build_data.py` and `index.template.html`. Run build scripts from that
extracted directory. The repository is a private review/release candidate.
