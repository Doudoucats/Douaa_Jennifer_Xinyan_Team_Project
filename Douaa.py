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


def main():

   #call the function that read the data
   samples = load_samples("cardio_train.csv")
   #call the function that cleans the sample in the data set
   cleaned = cleaned_data(samples)
   #make sure there is enough samples
   if len(cleaned) < 2:
       print("Not enough samples, you need at least 2 samples")
       print("Exiting...")
       return
    #print the existing data set number of rows vs the rows used after data cleaning
   print("Raw rows:", len(samples), "| Cleaned rows:", len(cleaned))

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


