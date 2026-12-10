# LP3 Jupyter Practical Exam Kit

This revision provides the practical programs as Jupyter Notebook (`.ipynb`) files instead of standalone `.py` scripts.

## Contents
- Group A – DAA: 5 notebooks (Fibonacci, Huffman, Fractional Knapsack, 0/1 Knapsack, N-Queens)
- Group B – Machine Learning: 5 notebooks (Uber Fare, Email Spam KNN/SVM, Bank Churn ANN, Gradient Descent, Diabetes KNN)
- Group C – Blockchain: 5 guided notebooks, plus `BankAccount.sol` and `StudentRecords.sol`
- Setup/ML_INSTALL_COMMANDS.md: separate installation command for each ML practical

## Open notebooks
1. Install Jupyter: `python -m pip install notebook`
2. Start it: `python -m notebook`
3. Open the extracted folder in Jupyter and open the required `.ipynb`.
4. Run cells from top to bottom using Run All.

You can also use Google Colab: upload a notebook to https://colab.research.google.com/ .

## Dataset note
ML notebooks try to load the expected CSV from the same folder. If it is not present, a small generated demo dataset is used so the algorithm can still be demonstrated. For actual manual dataset results, download the matching Kaggle CSV and upload it beside the notebook:
- Uber: `uber.csv`
- Email spam: `emails.csv` (the notebook also accepts common target names)
- Bank churn: `Churn_Modelling.csv`
- Diabetes: `diabetes.csv`

## Blockchain note
MetaMask and Remix are browser tools, not Python libraries. Follow the guided notebook steps. Solidity source files are included separately for easy copy/paste into https://remix.ethereum.org/ .
Use a local Remix VM or test network only for practical demonstrations. Never share your wallet Secret Recovery Phrase or private key.
