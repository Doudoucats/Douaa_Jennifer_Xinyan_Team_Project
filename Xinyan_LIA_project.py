
""" Function to apply linear and polynomial regression """

import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import PolynomialFeatures

def model_data(cleaned_sample):
    """Apply linear and polynomial regression"""
    age_list = []
    bp_list = []

    # Extracting age and systolic blood pressure
    for row in cleaned_sample:
        try:
            age_int = int(row[0])
            bp_val = float(row[1])
            age_list.append(age_int)
            bp_list.append(bp_val)
        except (ValueError, IndexError):
            continue # Skip invalid or incomplete rows

    # Converting the lists into NumPy arrays
    x = np.array(age_list).reshape(-1,1) # Reshape age into a single column
    y = np.array(bp_list)

    # Linear regression
    lin_model = LinearRegression()
    lin_model.fit(x, y) # Fit the model to the data
    y_pred = lin_model.predict(x) # Predict blood pressure

    # Evaluating linear model
    lin_r2 = r2_score(y, y_pred) # Calculating the coefficient of determination (R^2)
    lin_squared_error = np.sqrt(mean_squared_error(y, y_pred)) # Calculating the root mean squared error (RMSE)

    # Creating second degree polynomial features
    poly = PolynomialFeatures(degree=2, include_bias=False)
    x_poly = poly.fit_transform(x) # Transform age into age and age squared

    # Polynomial regression
    poly_model = LinearRegression()
    poly_model.fit(x_poly, y) # Fit the polynomial model
    y_poly_pred = poly_model.predict(x_poly)

    # Evaluating the polynomial model
    poly_r2 = r2_score(y, y_poly_pred)
    poly_squared_error = np.sqrt(mean_squared_error(y, y_poly_pred))

    # Return the models and evaluation results
    return x, y, lin_model, lin_r2, poly_model, poly, poly_r2, lin_squared_error, poly_squared_error

