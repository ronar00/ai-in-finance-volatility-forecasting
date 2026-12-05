# Volatility forecasting with neural networks

AI in Finance group project, HSG, autumn 2026 (Group 4: Nicholas, Elias, Ronar)

The question: can a neural network predict tomorrow's stock market volatility better than the simple models that are normally used for it? The data are daily realised volatilities of 25 stock indices from the Oxford-Man realized library, 2000 to February 2020.

Short answer: yes, but not by much. The LSTM is the best model, and a plain feedforward network is not better than ridge regression.

## What is in here

- `volatility_forecasting.ipynb` is the report and the code in one notebook. The outputs in it are from the run of 4 December 2026.
- `QUESTIONS_AND_ANSWERS.md` has short answers to questions that could come up in the presentation.
- `download_yahoo_data.py` downloads daily index prices from Yahoo Finance. It is meant for a robustness check that is not in the notebook yet.
- `output/figures` has the figures as PNG files for the slides.
- `output` also has the result tables as CSV files and, in `models`, the feedforward network and the LSTM of the last test block (the ones from section 7).

The raw data file (51 MB) is not in the repo. The notebook downloads it the first time it runs. `output/test_predictions.csv` is also missing because it is too big for the web upload, and the notebook writes it again on every run.

## Results

Test data are 2016 to February 2020, all 25 indices. The MSE is multiplied by 10,000. Direction accuracy is the share of days on which the forecast is on the right side of yesterday's volatility.

| Model | Test MSE | Direction accuracy |
|---|---|---|
| Training mean | 51.71 | 54.6% |
| Random walk | 20.53 | 50.9% |
| HAR | 14.59 | 65.5% |
| Ridge | 14.09 | 66.2% |
| Lasso | 14.09 | 66.2% |
| Elastic net | 14.09 | 66.2% |
| Feedforward network | 14.33 | 67.0% |
| LSTM | 13.79 | 67.3% |
| LSTM with the overnight return as third input | 13.69 | 67.7% |

For the networks the numbers are the average of five training runs. The LSTM is 5.5% below HAR and 2.1% below ridge, and all five of its runs beat ridge. Only one of the five feedforward runs does. The last row is an extension that was added after the main results (section 10 of the notebook). Its gain is small and the notebook explains why it should be read with care.

## Running it

You need Python 3.11 or newer.

```
git clone <link of this repo>
cd ai-in-finance-volatility-forecasting
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Then open the notebook and click Run > Run All Cells. On the first run the notebook downloads the data into a `data` folder. A full run takes a bit less than two hours on a machine with two CPU cores (57 minutes for sections 1 to 9 and 44 minutes for section 10).

## Running it on a GPU

Nothing in the notebook has to be changed. TensorFlow picks up an NVIDIA GPU by itself if it is installed with GPU support.

- On Linux, or on Windows inside WSL2, install it with `pip install "tensorflow[and-cuda]"`. On plain Windows it does not work, because TensorFlow dropped GPU support there after version 2.10.
- To check that the GPU is found: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`. If the list is empty, TensorFlow is using the CPU.
- Do not expect a huge speed-up. The networks are tiny (about 5,000 and 1,500 parameters).

## Read this before re-running or changing things

- The numbers will come out slightly different on another computer, and more so on a GPU, even though the seeds are fixed. The order of the models should stay the same. If it changes, that has to go into the report.
- The text in sections 8 to 11 quotes the numbers of the 4 December run. After a new run, the text has to be checked against the new outputs.
- Settings are chosen on the validation data. If something is changed because of the test results, the test error is not an honest number anymore.
- The last section of the notebook is the declaration on the use of AI tools. It is a draft and the group has to finish it before handing in.

## Data

Heber, G., Lunde, A., Shephard, N., & Sheppard, K. (2009). *Oxford-Man Institute's realized library*. Oxford-Man Institute, University of Oxford. The file used here is the copy that comes with the R package `highfrequency`.
