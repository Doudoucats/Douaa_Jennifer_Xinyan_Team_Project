#@ author = Douaa Ghouraf

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import csv

'''Reads the csv file'''
def load_samples(filename):
    samples = []
    try:
        with open(filename) as csvfile:
            csvreader = csv.reader(csvfile, delimiter=';')
            header= next(csvreader,None)
            if header is None:
                return samples
            for row in csvreader:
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
    return low <= num <= high

'''Clean the file'''
def cleaned_data (samples):
    cleaned_samples = []
    age_min = 10
    age_max = 85
    pression_min = 70
    pression_max = 200
    for row_data in samples:
        row = []
        age = row_data[1].strip() #remove special characters
        sys_bp = row_data[5].strip()

        try:
            age_int = int(age) / 365.25 #convert age in years
            bp_val = int(sys_bp)

            if is_between(bp_val, pression_min, pression_max) and is_between(age_int, age_min, age_max):
              row.append(age_int)
              row.append(bp_val)
              cleaned_samples.append(row)
        except ValueError:
            continue
    return cleaned_samples



def model_data(cleaned_sample):

    for row in cleaned_sample:

        try:
            age_int = row[0]
            bp_val = row[1]


        except ValueError:
            continue




