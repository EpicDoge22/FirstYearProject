import os
import numpy as np
import pandas as pd


path = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'

for filter in os.listdir(path):
    filter_path = os.path.join(path, filter)
    filter_data = pd.read_csv(f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/{filter}_Results_Final.dat', delimiter='\t')
    caution_list = []

    for i in range(len(filter_data['ID'])):
        galaxy_path = os.path.join(filter_path, f'{filter_data['obs_num'][i]}_{filter_data['ID'][i]}')

        log_path = os.path.join(galaxy_path, 'fit.log')

        log_file = open(log_path, 'r')
        log_text = log_file.readlines()
        reduced_chi_squared = float(log_text[10][12:])

        if reduced_chi_squared > 3:
            caution_list.append("Yes")

        else:
            caution_list.append("No")

    filter_data['Caution'] = caution_list
    filter_data.to_csv(f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/{filter}_Results_Final.dat', sep='\t', index=False)
