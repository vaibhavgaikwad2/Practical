"""Assignment 3: Bank churn neural-network classifier (sklearn MLP, lightweight cross-platform)."""
import sys
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

def demo():
    return pd.DataFrame({"CreditScore":[600,700,650,500,780,620,710,550,690,740]*20,
      "Geography":["France","Spain","Germany","France","Spain"]*40,
      "Gender":["Female","Male"]*100,"Age":[35,42,29,55,31,48,38,60,27,45]*20,
      "Balance":[50000,0,80000,120000,20000,90000,0,130000,40000,60000]*20,
      "Tenure":[2,5,3,8,4,6,1,9,2,7]*20,"NumOfProducts":[1,2,1,3,2,1,2,1,2,1]*20,
      "IsActiveMember":[1,1,0,0,1,0,1,0,1,1]*20,"Exited":[0,0,1,1,0,1,0,1,0,0]*20})

def main():
    df=pd.read_csv(sys.argv[1]) if len(sys.argv)>1 else demo()
    target=next((c for c in df.columns if c.lower() in ("exited","churn","target")),df.columns[-1])
    drop=[c for c in df if c.lower() in ("rownumber","customerid","surname")]
    X=df.drop(columns=[target]+drop); y=df[target]
    nums=X.select_dtypes(include="number").columns.tolist(); cats=[c for c in X if c not in nums]
    prep=ColumnTransformer([("num",Pipeline([("imp",SimpleImputer(strategy="median")),("scale",StandardScaler())]),nums),
      ("cat",Pipeline([("imp",SimpleImputer(strategy="most_frequent")),("oh",OneHotEncoder(handle_unknown="ignore"))]),cats)])
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y if y.nunique()>1 else None)
    model=Pipeline([("prep",prep),("nn",MLPClassifier(hidden_layer_sizes=(32,16),max_iter=500,early_stopping=True,random_state=42))])
    model.fit(Xtr,ytr); pred=model.predict(Xte)
    print("Accuracy:",round(accuracy_score(yte,pred),4))
    print("Confusion matrix:\n",confusion_matrix(yte,pred))
    print(classification_report(yte,pred,zero_division=0))
if __name__=="__main__": main()
