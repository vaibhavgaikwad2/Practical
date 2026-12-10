# LP3 Practical Exam Kit (Python + Solidity)

Prepared from the uploaded 100-page LP3 manual. Contents are arranged by the manual's groups and assignment numbers.

## Quick start
1. Install **Python 3.10+** from https://www.python.org/downloads/ (Windows: tick **Add Python to PATH**).
2. Open this folder in Terminal / Command Prompt.
3. Create an environment (recommended):
   - Windows: `py -m venv .venv` then `.venv\Scripts\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install common packages: `python -m pip install -r requirements.txt`
5. Run a practical: `python Group_A_DAA/01_fibonacci.py`

For a quick exam, the Group A and B scripts use command-line inputs and/or built-in sample data. ML assignments can optionally use the CSV datasets from the links in `DATASETS_AND_SETUP.md`. If a CSV is absent, scripts use a small built-in demonstration dataset so you can test the pipeline.

## Manual's sections
- **Group A – Design and Analysis of Algorithms (DAA):** Assignments 1–5 (Fibonacci, Huffman, Fractional Knapsack, 0/1 Knapsack, N-Queens).
- **Group B – Machine Learning:** Assignments 1–5 (Uber fare regression, email spam classification, bank churn neural-network classifier, gradient descent, diabetes KNN).
- **Group C – Blockchain Technology:** Assignments 1–5 (MetaMask installation, wallet creation, bank smart contract, student record smart contract, blockchain survey).

## Device compatibility
Python examples are cross-platform and use relative paths. CSV scripts accept a file path as an optional command-line argument. `requirements.txt` contains common ML libraries. Solidity assignments run in the browser using Remix IDE; no local Solidity compiler is required.

## Important exam notes
- Dataset links in the manual point to Kaggle. Download the CSV yourself and use the actual filename/path; Kaggle may require sign-in and the dataset owner may change filenames/columns.
- **Do not share your MetaMask Secret Recovery Phrase or private key** with anyone, in screenshots, or in this folder. Never use real money for a practical. Use a test network and test ETH only.
- Group C Assignments 1 and 2 are setup / wallet exercises, not Python coding questions. Assignment 5 is a written survey report.
- The manual does not mention Weka. It specifically names Firefox for MetaMask and Remix IDE for Solidity. The instructions below use those tools.
