"""Assignment 1: Uber fare prediction with Linear Regression and Random Forest."""
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error

def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dp, dl = np.radians(lat2-lat1), np.radians(lon2-lon1)
    a = np.sin(dp/2)**2 + np.cos(p1)*np.cos(p2)*np.sin(dl/2)**2
    return 2*r*np.arcsin(np.sqrt(a))

def demo_data():
    rng=np.random.default_rng(7); n=600
    lat=rng.uniform(40.6,40.9,n); lon=rng.uniform(-74.1,-73.7,n)
    lat2=lat+rng.normal(0,.03,n); lon2=lon+rng.normal(0,.03,n)
    dist=haversine(lat,lon,lat2,lon2)
    return pd.DataFrame({"pickup_latitude":lat,"pickup_longitude":lon,"dropoff_latitude":lat2,
        "dropoff_longitude":lon2,"passenger_count":rng.integers(1,6,n),
        "fare_amount":3+2.2*dist+rng.normal(0,1,n)})

def main():
    df = pd.read_csv(sys.argv[1]) if len(sys.argv)>1 else demo_data()
    target = next((c for c in df.columns if c.lower() in ("fare_amount","fare","price")), None)
    if not target: raise ValueError("Target fare column not found; expected fare_amount.")
    df=df.copy()
    for c in ("key","pickup_datetime","Unnamed: 0"):
        if c in df: df.drop(columns=c,inplace=True)
    coords=["pickup_latitude","pickup_longitude","dropoff_latitude","dropoff_longitude"]
    if all(c in df for c in coords):
        df["distance_km"]=haversine(*(df[c].astype(float).to_numpy() for c in coords))
        df.drop(columns=coords,inplace=True)
    df=df.replace([np.inf,-np.inf],np.nan).dropna(subset=[target])
    df=df[(df[target]>=0)]
    # Remove extreme target outliers with IQR rule.
    q1,q3=df[target].quantile([.25,.75]); iqr=q3-q1
    df=df[df[target].between(q1-1.5*iqr,q3+1.5*iqr)]
    X=df.drop(columns=target); y=df[target]
    nums=X.select_dtypes(include=np.number).columns.tolist()
    cats=[c for c in X.columns if c not in nums]
    prep=ColumnTransformer([("num",Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]),nums),
        ("cat",Pipeline([("impute",SimpleImputer(strategy="most_frequent")),("onehot",OneHotEncoder(handle_unknown="ignore"))]),cats)])
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
    for name,model in [("Linear Regression",LinearRegression()),("Random Forest",RandomForestRegressor(n_estimators=120,random_state=42,n_jobs=-1))]:
        pipe=Pipeline([("prep",prep),("model",model)])
        pipe.fit(Xtr,ytr); pred=pipe.predict(Xte)
        print(f"{name}: R2={r2_score(yte,pred):.4f}, RMSE={mean_squared_error(yte,pred)**.5:.4f}")
    print("Rows used:",len(df),"| Features:",list(X.columns))
if __name__=="__main__": main()
