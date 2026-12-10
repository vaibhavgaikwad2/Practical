# Dataset and software setup guide

## Group B datasets (from the manual)
1. Uber fare prediction: https://www.kaggle.com/datasets/yasserh/uber-fares-dataset
2. Email spam classification: https://www.kaggle.com/datasets/balaka18/email-spam-classification-dataset-csv
3. Bank customer churn: https://www.kaggle.com/barelydedicated/bank-customer-churn-modeling
4. Gradient descent: no dataset needed.
5. Diabetes KNN: search Kaggle for the diabetes dataset / `diabetes.csv` referenced by the assignment.

Download the CSV from Kaggle and keep it in the project folder or pass its full path to the script. The scripts try to recognize common column names. For an unfamiliar dataset schema, inspect `df.columns` and adjust the indicated target/feature columns.

## Python installation
- Download Python 3.10 or newer: https://www.python.org/downloads/
- Windows: during setup select **Add Python to PATH**.
- Verify: `python --version` (or `py --version`).
- Install dependencies: `python -m pip install -r requirements.txt`.
- If `python` is not found on Windows, try `py`; on macOS/Linux, try `python3`.

## MetaMask (Group C Assignments 1–2)
1. Install Firefox or Chrome from its official website.
2. Visit https://metamask.io/ and use its official download link to add the browser extension.
3. Create a wallet locally. Write the recovery phrase on paper and store it offline.
4. Never send the phrase/private key to a teacher, classmate, website, or this project. Do not put it in code or screenshots.
5. For a demonstration, use a test network and test tokens only. Do not buy tokens or connect to unknown sites.

## Remix IDE (Group C Assignments 3–4)
1. Open https://remix.ethereum.org/ in a browser.
2. Create `BankAccount.sol` or `StudentRecords.sol` in the File Explorer.
3. Paste the corresponding `.sol` file from `Group_C_Blockchain`.
4. In the Solidity Compiler tab, select a compiler compatible with the `pragma` line and click Compile.
5. In Deploy & Run Transactions, choose **Remix VM** for an offline/local demonstration. For a testnet deployment, connect MetaMask only after selecting a supported test network and ensure you use test ETH.
6. Deploy, expand the contract, call functions, and observe transaction details / gas in Remix.
7. Do not deploy to mainnet or use real funds for a college practical.

## Does this manual require Weka?
The uploaded manual's software requirement for Group C Assignment 1 says Mozilla Firefox, and the Solidity practicals describe browser-based Remix IDE. The manual pages reviewed do not prescribe Weka. You do not need Weka for the supplied Python/Remix solutions.
