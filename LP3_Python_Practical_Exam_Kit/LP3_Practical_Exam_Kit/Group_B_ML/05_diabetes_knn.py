"""Assignment 5: KNN classification on diabetes.csv; confusion matrix and metrics."""
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score, roc_auc_score, mean_squared_error

def demo():
    rng=np.random.default_rng(9); n=400
    x=rng.normal(size=(n,8)); y=((x[:,0]+x[:,1]*.8+rng.normal(size=n)*.8)>0.5).astype(int)
    return pd.DataFrame(x,columns=["Pregnancies","Glucose","BloodPressure","SkinThickness","Insulin","BMI","DiabetesPedigreeFunction","Age"]).assign(Outcome=y)

def main():
    df=pd.read_csv(sys.argv[1]) if len(sys.argv)>1 else demo()
    target=next((c for c in df.columns if c.lower() in ("outcome","diabetes","target","class")),df.columns[-1])
    X=df.drop(columns=[target]).select_dtypes(include=np.number); y=df[target]
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y if y.nunique()>1 else None)
    model=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),KNeighborsClassifier(n_neighbors=5))
    model.fit(Xtr,ytr); pred=model.predict(Xte)
    print("Confusion matrix:\n",confusion_matrix(yte,pred))
    print("Accuracy:",round(accuracy_score(yte,pred),4))
    print("Error rate:",round(1-accuracy_score(yte,pred),4))
    print("Precision:",round(precision_score(yte,pred,zero_division=0),4))
    print("Recall:",round(recall_score(yte,pred,zero_division=0),4))
    print("MSE:",round(mean_squared_error(yte,pred),4))
    if hasattr(model[-1],"predict_proba") and y.nunique()==2:
        print("ROC-AUC:",round(roc_auc_score(yte,model.predict_proba(Xte)[:,1]),4))
if __name__=="__main__": main()
