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
        with open(filename) as csvfile:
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

    #reading of the data from the csv file
    samples = load_samples("data/cardio_train.csv")
    #cleaning of the data only take valid values
    cleaned_samples = cleaned_data(samples)
    if len(cleaned_samples) < 2:
        print("Not enough samples, you need at least 2 samples")
        print("Exiting...")
        return

    #Call the linear and polynomial regression
    #call linear regression and polynomial regression with the cleaned_sample value as parameter'''
    #call the plot function here'''

if __name__ == "__main__":
                main()

