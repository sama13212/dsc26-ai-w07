# AI Usage

## Tools and What They Were Used For

- **ChatGPT:** Assisted with implementing the drift detection, PII protection, and prediction service modules; explaining the requirements; and preparing the documentation.
- **Python, NumPy, and Pandas:** Used to inspect the reference and current datasets and calculate the drift report.
- **Pytest:** Used to run the project's public tests and verify the implementation.

## PII Regex Limitations

The initial regex approach needed to account for more than simple phone numbers and IDs written as consecutive ASCII digits. Reviewing the task requirements revealed edge cases such as Arabic-Indic and mixed digits, spaces and dashes inside phone numbers, optional Egyptian country prefixes, and invalid national IDs with impossible dates or unknown governorate codes.

These cases were identified by comparing the initial approach against the task's required examples and edge cases, then refining the matching logic to handle them while preserving the original text offsets.

## Model Failure Behavior

If the prediction model is unavailable or returns an invalid result, the service automatically uses the rule-based risk calculation to provide the pharmacist with an alternative risk estimate instead of leaving the request unanswered.