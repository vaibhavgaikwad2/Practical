# Practical index – problem statement names, numbers and run commands

Page numbers below refer to the uploaded LP3 manual (PDF page number).

## Group A – DAA
| No. | Manual problem statement | Manual pages | File |
|---|---|---:|---|
| 1 | Write a program non-recursive and recursive program to calculate Fibonacci numbers and analyze their time and space complexity. | 1–5 | `Group_A_DAA/01_fibonacci.py` |
| 2 | Write a program to implement Huffman Encoding using a greedy strategy. | 6–16 | `Group_A_DAA/02_huffman.py` |
| 3 | Write a program to solve a fractional Knapsack problem using a greedy method. | 17–21 | `Group_A_DAA/03_fractional_knapsack.py` |
| 4 | Write a program to solve a 0-1 Knapsack problem using dynamic programming or branch and bound strategy. | 22–29 | `Group_A_DAA/04_01_knapsack.py` |
| 5 | Design n-Queens matrix having first Queen placed. Use backtracking to place remaining Queens to generate the final n-queen’s matrix. | 30–39 | `Group_A_DAA/05_n_queens.py` |

## Group B – Machine Learning
| No. | Manual problem statement | Manual pages | File |
|---|---|---:|---|
| 1 | Predict the price of the Uber rides from a given pickup point to the agreed drop-off location. | 40–43 | `Group_B_ML/01_uber_fare_regression.py` |
| 2 | Classify the email using the binary classification method. Use K-Nearest Neighbors and Support Vector Machine. | 44–45 | `Group_B_ML/02_email_spam_knn_svm.py` |
| 3 | Given a bank customer, build a neural network-based classifier that can determine whether they will leave or not in the next 6 months. | 46–51 | `Group_B_ML/03_bank_churn_neural_network.py` |
| 4 | Implement Gradient Descent Algorithm to find the local minima of a function; example y=(x+3)^2 starting from x=2. | 52–54 | `Group_B_ML/04_gradient_descent.py` |
| 5 | Implement K-Nearest Neighbors algorithm on diabetes.csv dataset. Compute confusion matrix, accuracy, error rate, precision and recall. | 55–60 | `Group_B_ML/05_diabetes_knn.py` |

## Group C – Blockchain Technology
| No. | Manual problem statement | Manual pages | Solution |
|---|---|---:|---|
| 1 | Installation of Metamask. | 61–68 | `Group_C_Blockchain/01_02_MetaMask_practical_steps.md` |
| 2 | Create your own wallet using Metamask for crypto transactions. | 69–75 | Same guide |
| 3 | Write a smart contract on a test network for bank account operations: deposit money, withdraw money, show balance. | 76–85 | `Group_C_Blockchain/03_BankAccount.sol` |
| 4 | Write a program in Solidity to create Student data using structures, arrays and fallback; deploy and observe transaction fee and gas values. | 86–90 | `Group_C_Blockchain/04_StudentRecords.sol` |
| 5 | Write a survey report on types of Blockchains and its real time use cases. | 91–99 | `Group_C_Blockchain/05_Blockchain_Survey_Report.md` |

## Run commands
Run from the extracted main folder:

```bash
python Group_A_DAA/01_fibonacci.py
python Group_A_DAA/02_huffman.py
python Group_A_DAA/03_fractional_knapsack.py
python Group_A_DAA/04_01_knapsack.py
python Group_A_DAA/05_n_queens.py

python Group_B_ML/01_uber_fare_regression.py
python Group_B_ML/02_email_spam_knn_svm.py
python Group_B_ML/03_bank_churn_neural_network.py
python Group_B_ML/04_gradient_descent.py
python Group_B_ML/05_diabetes_knn.py
```

For a real dataset, append its path, for example:
`python Group_B_ML/05_diabetes_knn.py diabetes.csv`

The Group B scripts use demo data when no path is supplied, so you can verify that the code executes even before downloading Kaggle datasets.
