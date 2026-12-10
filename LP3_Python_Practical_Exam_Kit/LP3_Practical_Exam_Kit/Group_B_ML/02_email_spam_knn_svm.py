"""Assignment 2: Email spam binary classification using KNN and SVM."""
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

def demo():
    rng=np.random.default_rng(2); X=rng.poisson(1.2,(500,30)); y=(X[:,:5].sum(axis=1)>7).astype(int)
    return pd.DataFrame(X,columns=[f"word_{i}" for i in range(X.shape[1])]).assign(spam=y)

def main():
    df=pd.read_csv(sys.argv[1]) if len(sys.argv)>1 else demo()
    target=next((c for c in df.columns if c.lower() in ("spam","prediction","label","class","target")),df.columns[-1])
    y=df[target]; X=df.drop(columns=[target])
    # Remove email identifier-like columns.
    X=X.select_dtypes(include=np.number)
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y if y.nunique()>1 else None)
    for name,model in [("KNN",KNeighborsClassifier(n_neighbors=5)),("SVM",LinearSVC(max_iter=10000))]:
        pipe=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),model)
        pipe.fit(Xtr,ytr); pred=pipe.predict(Xte)
        print(f"\n{name} accuracy: {accuracy_score(yte,pred):.4f}")
        print("Confusion matrix:\n",confusion_matrix(yte,pred))
        print(classification_report(yte,pred,zero_division=0))
if __name__=="__main__": main()
