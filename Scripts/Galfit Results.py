import os
import pandas as pd
import re
import numpy as np
import math

path = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'
filters = ['F277W', 'F444W', 'F115W', 'F150W']

# === Logging helper ===
def log_skipped_directory(filename, reason, filter):
    dir_name = os.path.basename(os.path.dirname(filename))
    with open("../Science Files/skipped_dirs.txt", "a") as log_file:
        log_file.write(f"{filter}_{dir_name}\t{reason}\n")

# === Sersic block extraction with flags ===
def extract_last_sersic_block(filename, filter):
    with open(filename, 'r') as file:
        lines = file.readlines()

    sersic_blocks = []
    current_block = []

    for line in lines:
        if line.startswith(" sersic    :"):
            if current_block:
                sersic_blocks.append(current_block)
            current_block = [line.strip()]
        elif current_block and line.strip():
            current_block.append(line.strip())

    if current_block:
        sersic_blocks.append(current_block)

    if not sersic_blocks:
        log_skipped_directory(filename, "Malformed block", filter)
        return None

    model_one = sersic_blocks[-1]
    extracted_numbers = []

    for line in model_one:
        if '*' in line or 'nan' in line.lower():
            log_skipped_directory(filename, "Asterisk or NaN", filter)
            return None
        numbers = re.findall(r"[-+]?\d*\.*\d+(?:[eE][-+]?\d+)?", line)
        try:
            cleaned_numbers = [float(num) for num in numbers]
        except ValueError:
            log_skipped_directory(filename, "Malformed block", filter)
            return None
        extracted_numbers.append(cleaned_numbers)

    if len(extracted_numbers) < 2:
        log_skipped_directory(filename, "Malformed block", filter)
        return None

    values_model_1 = extracted_numbers[0]
    sigma_model_1 = extracted_numbers[1]

    for val, sig in zip(values_model_1, sigma_model_1):
        if val == 0 or not math.isfinite(val) or not math.isfinite(sig):
            log_skipped_directory(filename, "Malformed block", filter)
            return None
        # if abs(sig) > 0.1 * abs(val):
        #     log_skipped_directory(filename, "Uncertainty > 10%", filter)
        #     return None

    return values_model_1, sigma_model_1

# === Main loop ===
for filter in filters:
    path2 = os.path.join(path, filter)
    results_file_path = f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/{filter} Results Final.dat'
    Filter_df = pd.read_csv(results_file_path, delimiter='\t')

    for filename in os.listdir(path2):
        galaxy_id = filename.split('_')[1]

        imgblock_file = os.path.join(path2, filename, f'{galaxy_id}.fits')
        log_file = os.path.join(path2, filename, f'fit.log')

        if not os.path.isfile(imgblock_file):
            log_skipped_directory(log_file, "Galfit Crashed", filter)
            continue

        # if not os.path.isfile(log_file):
        #     log_skipped_directory(log_file, "Missing fit.log")
        #     continue

        sersic_data = extract_last_sersic_block(log_file, filter)

        if sersic_data is None:
            continue

        data_model_1 = [item for pair in zip(sersic_data[0], sersic_data[1]) for item in pair]
        row_1 = [filename] + data_model_1

        with open(results_file_path, 'a') as file:
            np.savetxt(file, [row_1], delimiter='\t', fmt='%s')
