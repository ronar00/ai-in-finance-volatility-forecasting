# Questions the group should be able to answer

Short answers for the presentation and the discussion. Presenters are picked at random, so all three should know them. The numbers come from the notebook run of 4 December 2026.

## The project in one sentence

An LSTM forecasts next-day realised volatility of 25 equity indices slightly better than the standard linear models (test MSE 5.5% below HAR, 2.1% below ridge), and a plain feedforward network does not beat ridge. With the overnight return as a third input the LSTM gets a little better again (6.2% below HAR).

## Topic and data

**Why volatility and not returns?**
Volatility is persistent, so there is something to forecast. For the S&P 500 the correlation between today's and yesterday's volatility is 0.81. Returns are close to unpredictable. Volatility forecasts are also used in practice, for risk limits, position sizing and option pricing.

**What is realised volatility?**
The volatility that happened on a day, computed from 5-minute returns within that day. It is shown per year, so 0.15 means 15%.

**Why the Oxford-Man library and not FRED or Yahoo Finance?**
FRED is a macro database. It has no intraday prices, so realised volatility cannot be computed from it, and its VIX series is the volatility implied by options, which is something else. Yahoo Finance only has daily open, high, low and close, so volatility could only be approximated. The Oxford-Man library measures it from 5-minute prices for 31 indices.

**Why does the data end in February 2020?**
The library is no longer maintained and the public copy stops on 21 February 2020. This is a limitation: the test period has no crisis.

**Why 25 indices and not all 31?**
Six indices start after 2002. They are left out so that every index has a long training history.

## Method

**How is look-ahead bias avoided?**
- The split is by date and never shuffled.
- Inputs end at the close of day t and the target is day t+1.
- Means and standard deviations for the normalisation come from the training rows only.
- 35 calendar days are left out before each validation and test block (lookback of 22 days plus the 1-day horizon).
- A sample only uses the history of its own index, so markets in different time zones are not mixed.

**What is the walk-forward evaluation?**
Four test blocks: 2016, 2017, 2018 and 2019 to February 2020. For each block the models are fitted again on everything before it. The two years before the block are the validation set. The training window grows over time (expanding window).

**Why softplus and MSE?**
Volatility is positive and continuous. Softplus keeps the forecast positive without an upper limit. A sigmoid would cap it at 100%, and a linear output could go negative. MSE is the standard loss for regression. This is the reasoning of mock exam question B1.

**Why these benchmarks?**
- Training mean and random walk are the trivial forecasts every model has to beat.
- HAR is the standard model for realised volatility: a regression on the daily, weekly and monthly average.
- Ridge, lasso and elastic net get the same 44 inputs as the feedforward network. If a network beats them, the gain comes from nonlinearity and not from better inputs.

**What is the difference between ridge, lasso and elastic net?**
All three are linear regressions with a penalty on large coefficients. Ridge shrinks them, lasso can set them to exactly zero, elastic net mixes both. Here they give almost the same error (14.09), because there are only 44 inputs and more than 80,000 training rows.

**Why a feedforward network and an LSTM?**
They are the two architectures from the course notebooks. The feedforward network sees the 44 numbers without any order. The LSTM reads the 22 days in sequence and reuses the same weights for each day.

**How were the hyperparameters chosen?**
On the validation set of the first block only. First the learning rate (0.01, 0.001, 0.0001), then size and dropout. Twelve configurations in total. The test data were not used.

**What was chosen?**
Feedforward: two hidden layers (64 and 32 units), learning rate 0.01, no dropout. LSTM: 16 units, learning rate 0.0001, no dropout. Both use early stopping with a patience of 6 epochs.

**Why five seeds?**
Training is random (starting weights, order of batches). If the ranking changed from seed to seed, the difference would be noise. Here all five LSTM runs beat ridge, and only one of five feedforward runs does.

**Why is the validation loss below the training loss?**
The training period contains the 2008 crisis with very large errors. The validation years were calm. It is not a bug.

**Why no GPU?**
The networks are small: about 5,000 parameters for the feedforward network and about 1,500 for the LSTM. For models this small a GPU does not help, as in the Week 4 lecture. The whole notebook runs in a bit less than two hours on a laptop.

## Results

**Main numbers (test MSE times 10,000, 2016 to February 2020)**

| Model | Test MSE | Direction accuracy |
|---|---|---|
| Training mean | 51.71 | 54.6% |
| Random walk | 20.53 | 50.9% |
| HAR | 14.59 | 65.5% |
| Ridge | 14.09 | 66.2% |
| Feedforward network | 14.33 | 67.0% |
| LSTM | 13.79 | 67.3% |
| LSTM with the overnight return (section 10) | 13.69 | 67.7% |

**What is direction accuracy?**
The share of days on which the forecast is on the right side of yesterday's volatility. Always answering "down" gives 50.9%.

**Is a gain of 2% over ridge meaningful?**
It is small. The argument for it is consistency: five of five seeds, all four test blocks, 23 of 25 indices against HAR, calm and turbulent days. No statistical test was done, and the notebook says so.

**Why does the feedforward network not beat ridge?**
It has the same inputs and more flexibility, but on noisy data that flexibility alone does not pay off. This matches the course message that simple models are hard to beat in finance.

**Why does the LSTM do better?**
Two plausible reasons. Its structure fits the data, because it reads the days in order. And it can represent the leverage effect: volatility rises after a fall in prices but not after a rise. A linear model can only draw a straight line there (figure 5).

**Why do all models miss the spike of February 2018?**
They only know the volatility up to yesterday. No model in the notebook predicts a jump, they all react one day later.

## The extension (section 10)

**What was added?**
A third input per day: the overnight return, from the close of the day before to the open of the same day. Realised volatility only covers trading hours, so news that arrives while the market is closed is missing from the first two inputs.

**Is that look-ahead bias?**
No. The overnight return of day t is known at the open of day t. The inputs still end at the close of day t and the target is day t+1.

**How was it decided to keep it?**
On the validation data. The average validation MSE of the LSTM fell from 19.15 to 18.89, and that of ridge from 19.72 to 19.61. Only after that were the test data looked at.

**What did it bring on the test data?**
LSTM: 13.79 to 13.69 (0.7% lower). Ridge: 14.09 to 14.02. Four of five LSTM runs improved. Direction accuracy of the LSTM: 67.3% to 67.7%.

**Is that a real improvement?**
It is a tendency. The gain (0.10) is smaller than the spread between the five seeds (13.60 to 13.74). And the section was added after the main results were known, so the test data were looked at a second time. The notebook says both.

**What else was tried?**
On the validation data of the first block: longer training for the LSTM, the logarithm of volatility as input, and two more series from the data file (volatility from negative 5-minute returns only, and a jump measure). None gave a clear improvement, so they are not in the notebook.

## Limitations

- The data end before the COVID crash and the test period is calm.
- The gains are small and not tested for statistical significance.
- The search is small, and the LSTM reached the limit of 60 epochs.
- The extension is a second look at the same test data.
- MSE gives a lot of weight to a few turbulent days.
- Only a one-day horizon, and no test of the economic value of the forecasts.

## Use of AI

The course requires a detailed declaration. The notebook ends with a draft that says what Claude did (topic and design proposal, first version of the code, the training runs, the extension in section 10, the draft of the text). The group has to complete it with what it did itself, and should be ready to explain every part of the code.
