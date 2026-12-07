#@authors = Douaa Ghouraf, Jennifer Vu, Xinyan Huang

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import csv #used to read the data from the csv file
#to do the linear regression and polynomial regression
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import PolynomialFeatures

'''Reads the csv file'''
def load_samples(filename):
    samples = []
    try:
        with open(filename, encoding="utf-8") as csvfile:
            csvreader = csv.reader(csvfile, delimiter=';') #read the file and precise that the data is seperated by ";"
            header= next(csvreader,None)
            if header is None:
                return samples
            for row in csvreader: #read row
                if row:
                    samples.append(row)
                if not row:
                    continue
    except FileNotFoundError:
        print("File not found")
        return []

    return samples

'''function that determine of value in between min and max of two values'''
def is_between(num, low, high):
    return low <= num <= high #return either true or false if the value is in between the limits

'''Clean the file'''
def cleaned_data (samples):
    cleaned_samples = []
    age_min = 10
    age_max = 85
    age_col_index = 1
    pressure_col_index = 5
    pression_min = 70
    pression_max = 200
    for row_data in samples:
        row = []
        #if the csv file's row doesn't have data in index 1 & 5 ignore it
        if len(row_data) <= max(age_col_index, pressure_col_index):
            continue
        #In csv file, age is found in column no 1 and the data for the sys pressure is in the column 5 in the csv file
        age = row_data[age_col_index].strip() #remove special characters
        sys_bp = row_data[pressure_col_index].strip()
        try:
            age_int = int(age) / 365.25 #convert age in years
            bp_val = int(sys_bp)

            #call the function is between, we only accept values that respect the condition
            if is_between(bp_val, pression_min, pression_max) and is_between(age_int, age_min, age_max):
              row.append(age_int) #add if the condition is respected
              row.append(bp_val)
              cleaned_samples.append(row)
        except ValueError: #Invalid age or sys pressure value =>convertion won't work which creates a mistake
            continue #ignore and loop back
    return cleaned_samples

#function that
def model_data(cleaned_sample):
    """Apply linear and polynomial regression"""
    age_list = []
    bp_list = []
    #extract data
    for row in cleaned_sample:
        try:
            age_int = float(row[0])
            bp_val = float(row[1])
            age_list.append(age_int)
            bp_list.append(bp_val)
        except (ValueError, IndexError):
            continue  # Skip invalid or incomplete rows

    # Converting the lists into NumPy arrays
    x = np.array(age_list).reshape(-1, 1)  # Reshape age into a single column
    y = np.array(bp_list)

    # Linear regression
    lin_model = LinearRegression()
    lin_model.fit(x, y)  # Fit the model to the data
    y_pred = lin_model.predict(x)  # Predict blood pressure

    # Evaluating linear model
    lin_r2 = r2_score(y, y_pred)  # Calculating the coefficient of determination (R^2)
    lin_squared_error = np.sqrt(mean_squared_error(y, y_pred))  # Calculating the root mean squared error (RMSE)

    # Creating second degree polynomial features
    poly = PolynomialFeatures(degree=2, include_bias=False)
    x_poly = poly.fit_transform(x)  # Transform age into age and age squared

    # Polynomial regression
    poly_model = LinearRegression()
    poly_model.fit(x_poly, y)  # Fit the polynomial model
    y_poly_pred = poly_model.predict(x_poly)

    # Evaluating the polynomial model
    poly_r2 = r2_score(y, y_poly_pred)
    poly_squared_error = np.sqrt(mean_squared_error(y, y_poly_pred))

    # Return the models and evaluation results
    return x, y, lin_model, lin_r2, poly_model, poly, poly_r2, lin_squared_error, poly_squared_error


# function to visualize the plots
def plot_data(x, y, lin_model, poly_model, poly):
    if len(x) < 2:
        print("Not enough data points to plot.")
        return
    else:
        # Generate a scatter plot, line plot, and density plot
        y_lin = lin_model.predict(x)
        y_poly = poly_model.predict(poly.transform(x))

        x_line = np.linspace(x.min(), x.max(), 200).reshape(-1, 1)
        lin_line = lin_model.predict(x_line)
        poly_line = poly_model.predict(poly.transform(x_line))

        # Scatter plot (Matplotlib)
        # Only 3000 random points are drawn: 69,000+ points would be unreadable

        plt.figure(figsize=(9, 6))
        plt.scatter(x, y, s=8, alpha=0.3, label=f"Patients (n = {len(x)})")
        plt.plot(x_line, lin_line, color="red", linewidth=2, label="Linear regression")
        plt.plot(x_line, poly_line, color="green", linewidth=2, linestyle="--",
                 label="Polynomial regression (degree 2)")
        plt.title("Systolic Blood Pressure vs Age")
        plt.xlabel("Age (years)")
        plt.ylabel("Systolic blood pressure (mmHg)")
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig("scatter_age_vs_sbp.png", dpi=150)
        plt.show()

        # Line plot (Matplotlib)
        # Average systolic pressure for each whole year of age
        ages_rounded = np.round(x.flatten()).astype(int)
        years = np.unique(ages_rounded)
        mean_bp = np.array([y[ages_rounded == year].mean() for year in years])

        plt.figure(figsize=(9, 6))
        plt.plot(years, mean_bp, marker="o", label="Mean systolic pressure")
        plt.plot(x_line, lin_line, color="red", label="Linear regression")
        plt.plot(x_line, poly_line, color="green", linestyle="--", label="Polynomial regression")
        plt.title("Average Systolic Blood Pressure by Age")
        plt.xlabel("Age (years)")
        plt.ylabel("Mean systolic blood pressure (mmHg)")
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig("line_mean_sbp_by_age.png", dpi=150)
        plt.show()

        # Density plot (seaborn.kdeplot)
        plt.figure(figsize=(9, 6))
        sns.kdeplot(y, fill=True, label="Actual systolic pressure")
        sns.kdeplot(y_lin, fill=True, label="Linear model predictions")
        plt.title("Distribution of Systolic Blood Pressure")
        plt.xlabel("Systolic blood pressure (mmHg)")
        plt.ylabel("Density")
        plt.legend()
        plt.tight_layout()
        plt.savefig("density_sbp.png", dpi=150)
        plt.show()


# Function that saves the resutsl and prediction in a CSV file
def save_results(x, y, lin_model, poly_model, poly, lin_r2, poly_r2,
                 lin_rmse, poly_rmse, filename="results.csv"):
    y_lin = lin_model.predict(x)
    y_poly = poly_model.predict(poly.transform(x))

    with open(filename, "w") as file:
        # Summary of the models at the top of the file
        file.write("Model,R2,RMSE (mmHg)\n")
        file.write(f"Linear,{lin_r2:.4f},{lin_rmse:.2f}\n")
        file.write(f"Polynomial (degree 2),{poly_r2:.4f},{poly_rmse:.2f}\n")
        file.write("\n")

        # Table with one line per patient
        file.write("age_years,actual_systolic,linear_prediction,polynomial_prediction\n")
        for i in range(len(x)):
            file.write(f"{x[i][0]:.2f},{y[i]:.0f},{y_lin[i]:.2f},{y_poly[i]:.2f}\n")

    print(f"The results are saved in {filename}")


def main():

   #call the function that read the data
   samples = load_samples("data/cardio_train.csv") #use the data folder to get the csv file's data
   #call the function that cleans the sample in the data set
   cleaned = cleaned_data(samples)
   #make sure there is enough samples
   if len(cleaned) < 2:
       print("Not enough samples, you need at least 2 samples")
       print("Exiting...")
       return
    #print the existing data set number of rows vs the rows used after data cleaning
   print("Raw data rows:", len(samples), "| Cleaned data rows:", len(cleaned))

   # Call the linear and polynomial regression
   x, y, lin_model, lin_r2, poly_model, poly, poly_r2, lin_rmse, poly_rmse = model_data(cleaned)

    #Print the R2 values and RMSE
   print("Linear model: SBP =", round(lin_model.coef_[0], 3), "* age +", round(lin_model.intercept_, 2))
   print("Linear R2:", round(lin_r2, 4), "| RMSE:", round(lin_rmse, 2))
   print("Polynomial R2:", round(poly_r2, 4), "| RMSE:", round(poly_rmse, 2))

    #call the visualize plot
   plot_data(x, y, lin_model, poly_model, poly)
   #Call the save results plot
   save_results(x, y, lin_model, poly_model, poly, lin_r2, poly_r2, lin_rmse, poly_rmse)




main()


