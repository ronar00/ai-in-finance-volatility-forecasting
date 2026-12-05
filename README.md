# Forecasting realised volatility with neural networks

Group project for AI in Finance (University of St.Gallen, Prof. Lukas Gonon).

**Question.** Can a neural network forecast the next-day realised volatility of stock indices better than the simple models that are normally used for it (random walk, HAR, ridge, lasso, elastic net), when all models are evaluated the same way: in time order, with a gap between the sets, and on test years that were not used for choosing any setting?

**Short answer.** Yes, but only a little. The LSTM has the lowest test error (MSE 13.79, which is 5.5% below HAR and 2.1% below ridge), and all five of its training runs beat ridge. A plain feedforward network (14.33) does not beat ridge (14.09). When ridge gets a leverage term, the negative returns as extra inputs, it reaches 13.90, and the lead of the LSTM over it is not significant in a Diebold-Mariano test (p = 0.08). With QLIKE as the loss instead of the MSE, none of the fitted models is significantly better than another.

| Test MSE x 10,000, 2016 to February 2020, 25 indices | Test MSE | Against HAR |
|---|---|---|
| Random walk | 20.53 | +40.7% |
| HAR | 14.59 | |
| Ridge | 14.09 | -3.4% |
| Ridge with leverage | 13.90 | -4.7% |
| Feedforward network (mean of 5 single runs) | 14.33 | -1.8% |
| LSTM (mean of 5 single runs) | 13.79 | -5.5% |
| LSTM with the overnight return as a third input | 13.69 | -6.2% |

The notebook follows the six steps of the general recipe from the first lecture (learning problem, model, data, challenges, training, robustness). A table at the top says which section covers which step.

## Quick start

1. Install Python 3.11 or newer.

2. Get the code and the packages.

```
git clone https://github.com/ronar00/ai-in-finance-volatility-forecasting.git
cd ai-in-finance-volatility-forecasting
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

3. Run the notebook.

```
jupyter lab
```

Open `volatility_forecasting.ipynb` and click Run > Run All Cells. The first run downloads the data (51 MB) into a `data` folder. A full run takes a bit less than two hours on two CPU cores.

4. GPU (optional). Nothing in the notebook has to be changed. On Linux or WSL2 install TensorFlow with `pip install "tensorflow[and-cuda]"` and it finds an NVIDIA GPU by itself.
The networks are small (about 5,000 and 1,500 parameters), so the speed-up is modest.

## Reproducibility

- Seeds are fixed, and each network is trained five times (seeds 1 to 5). The tables show the mean error of the five runs.
- The outputs in the notebook are from the run of 4 December 2026 on a CPU. Section 11 was added on 5 December from the saved forecasts of that run.
- The data are the Oxford-Man realized library, in the copy that comes with the R package `highfrequency` (it ends on 21 February 2020). The notebook downloads the file, it is not in the repo.
- On another computer, and more so on a GPU, the numbers come out slightly different. The order of the models should stay the same.

## Repository layout

```
.
├── volatility_forecasting.ipynb        report and code in one notebook, 12 sections
├── requirements.txt                    Python packages
├── download_yahoo_data.py              Yahoo Finance prices for a check that is not in the notebook yet
└── output/                             everything the notebook writes
    ├── results_table.csv               main results (section 8)
    ├── validation_scores.csv           validation error per block and model
    ├── hyperparameter_search.csv       the 12 settings tried on the validation set (section 6)
    ├── results_extension.csv           overnight return as a third input (section 10)
    ├── validation_scores_3_inputs.csv  validation error for section 10
    ├── results_leverage.csv            leverage benchmarks and QLIKE (section 11)
    ├── validation_scores_leverage.csv  validation error for section 11
    ├── diebold_mariano.csv             significance tests (section 11)
    ├── figures/                        figures 1 to 7 as PNG
    └── models/                         feedforward network and LSTM of the last test block
```

`output/test_predictions.csv` (14 MB) is too big for the repo. The notebook writes it on every run.

## Working together

- Pull before you start, commit small, push often.
- If you rerun the notebook, commit the notebook and the `output` folder together. The text in sections 8 to 12 quotes the numbers, so check it against the new outputs.
- Change settings because of the validation results, never because of the test results.

The declaration on the use of AI tools is the last section of the notebook.

## Data

Heber, G., Lunde, A., Shephard, N., & Sheppard, K. (2009). *Oxford-Man Institute's realized library* (Version 0.3). Oxford-Man Institute, University of Oxford. Copy from the R package `highfrequency`: https://github.com/jonathancornelissen/highfrequency
