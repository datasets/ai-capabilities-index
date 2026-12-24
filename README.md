The best AI model's score rose 20 points in 2026, after 16 in 2025 and 18 in 2024. The scores come from the Epoch Capabilities Index, which squeezes results from dozens of AI tests into one number per model. This table has 292 models released since February 2023. Figures quoted here are from the download of 24 December 2026.

## What stands out

- **The top score rose from 157 to 177 in 2026.** OpenAI's GPT-5.2 Pro held the record at the end of 2025, and its GPT-Ada at the end of 2026.
- **The makers did not move together.** Between the end of 2024 and the end of 2025, then over 2026, OpenAI's best model gained 16 and then 20 points, Anthropic's 18 and then 24, and Google's 22 and then 18.
- **The newest top scores are shaky.** Epoch's 90% range for GPT-Ada runs from 173 to 183, ten points wide. For o1, the best model at the end of 2024, it is three points wide.
- **The last ten days of 2026 matter.** GPT-Ada came out on 21 December, to a limited group of users. Without it the year's gain would be 17 points, not 20.

## Data

`data/scores.csv` has one row per model: name, release date, score, the low and high ends of Epoch's 90% range, maker, country and how the public can use it.

`data/record-holders.csv` lists the models that beat every earlier one, with the size of each step. DataHub works it out from the scores.

## Caveats

- **Only gaps mean anything.** The scale is fixed by setting Claude 3.5 Sonnet at 130 and GPT-5 at 150. A score of 177 is not "18% better" than 150.
- **Old scores move.** Epoch refits all the models together whenever it adds results, so scores shift with no new test of that model. On its figures of 1 September 2026, OpenAI's best model gained 12 points in 2025. On these it gained 16. Keep a copy if you need to quote it later.
- **Release dates are Epoch's.** A few are later than the name suggests: "GPT-4 Turbo (Nov 2023)" is dated January 2024.
- Some of the test results behind the scores were published by the makers themselves. Epoch adds its own tests and independent leaderboards to balance this.
- Some models are missing. There is no Google model between September 2024 and January 2025, though Epoch's September chart had one from December 2024. With a score like its February 2025 version, Google's gains would be 19 and then 18.
- The tests lean towards maths, coding and questions with a checkable answer.

## Source and licence

Epoch AI, [Epoch Capabilities Index](https://epoch.ai/eci). Epoch AI says: "Epoch AI's data is free to use, distribute, and reproduce provided the source and authors are credited under the Creative Commons Attribution license." That is CC BY 4.0. Please credit Epoch AI. We renamed the columns, rounded scores to two decimals and left "Unknown" access blank.

How hard each test is, on the same scale, is in [AI Benchmark Difficulty Rankings](https://datahub.io/core/ai-benchmark-difficulty).

## Upkeep

Updated weekly from Epoch AI's file.
