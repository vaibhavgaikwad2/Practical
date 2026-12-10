# ML practical-wise installation commands

Run the command in the first cell of the matching notebook. In Jupyter, use `%pip` (recommended) so packages install into the active notebook kernel.

## Group B – Assignment 1: Uber Fare Prediction
```python
%pip install pandas numpy matplotlib seaborn scikit-learn
```

## Group B – Assignment 2: Email Spam Classification (KNN + SVM)
```python
%pip install pandas numpy scikit-learn matplotlib seaborn
```

## Group B – Assignment 3: Bank Customer Churn (Neural Network / Keras)
```python
%pip install pandas numpy scikit-learn matplotlib tensorflow
```
If TensorFlow installation fails on your computer, use a supported 64-bit Python version (Python 3.10 or 3.11 is a practical choice) and install in a fresh virtual environment. TensorFlow compatibility varies by OS, Python version and hardware.

## Group B – Assignment 4: Gradient Descent
No external libraries required. (Optional plotting: `%pip install numpy matplotlib`.)

## Group B – Assignment 5: Diabetes KNN
```python
%pip install pandas numpy matplotlib seaborn scikit-learn
```

## All ML libraries together (optional)
```python
%pip install pandas numpy matplotlib seaborn scikit-learn tensorflow
```

After installation, restart the Jupyter kernel if prompted. Do not install packages one by one unless the notebook needs them.
