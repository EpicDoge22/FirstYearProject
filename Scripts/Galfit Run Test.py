import os
import subprocess

import pandas as pd
from astropy.io import fits
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from astropy.stats import sigma_clipped_stats

path = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'
filters = ['F115W', 'F150W', 'F277W', 'F444W']

# test_galaxies = [
#     'o038_95419', 'o039_236682', 'o121_144958', 'o091_122025', 'o023_208838',
#     'o063_125749', 'o038_96616', 'o086_118377', 'o092_112505', 'o035_181530',
#     'o043_138643', 'o135_38461', 'o058_123142', 'o085_120532', 'o121_142793',
#     'o166_89072', 'o046_132660', 'o015_209935'
# ]

df = pd.read_excel('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Galfit Peculiarities.xlsx', header=None)


data_list = []
model_list = []
residual_list = []
valid_galaxies = []

pos=3
for galaxy in os.listdir(f'{path}/{filters[pos]}'):
    id = galaxy.split('_')[1]
    output_file = os.path.join(path, filters[pos], galaxy, f'{id}.fits')

    if os.path.exists(output_file):
        hdul = fits.open(output_file)
        data = hdul[1].data
        model = hdul[2].data
        residual = hdul[3].data
        valid_galaxies.append(galaxy)
    else:
        continue

    data_list.append(data)
    model_list.append(model)
    residual_list.append(residual)

# Helper function to plot subsets
def plot_subset(start, end, data_list, model_list, residual_list):
    plt.figure(figsize=(7,7))

    for i, idx in enumerate(range(start, end), start=1):
        mean1, median1, std1 = sigma_clipped_stats(data_list[idx], sigma = 3.0)
        mean2, median2, std2 = sigma_clipped_stats(model_list[idx], sigma=3.0)
        mean3, median3, std3 = sigma_clipped_stats(residual_list[idx], sigma=3.0)

        norm1 = Normalize(vmin=-3 * std1, vmax=3 * std1)
        norm2 = Normalize(vmin=-3 * std2, vmax=3 * std2)
        norm3 = Normalize(vmin=-3 * std3, vmax=3 * std3)

        plt.subplot(3, 3, i * 3 - 2)
        plt.imshow(data_list[idx], cmap='gray_r', norm=norm1, origin='lower')
        plt.title(f'Data {valid_galaxies[idx]}')
        plt.axis('off')

        plt.subplot(3, 3, i * 3 - 1)
        plt.imshow(model_list[idx],  cmap='gray_r', norm=norm2, origin='lower')
        plt.title(f'Model {valid_galaxies[idx]}')
        plt.axis('off')

        plt.subplot(3, 3, i * 3)
        plt.imshow(residual_list[idx],  cmap='gray_r', norm=norm3, origin='lower')
        plt.title(f'Residual {valid_galaxies[idx]}')
        plt.axis('off')

    plt.tight_layout()
    plt.suptitle(f'{filters[pos]}')
    plt.show()

# Dynamically generate subsets of 3 and plot
step = 3
for start in range(0, len(valid_galaxies), step):
    end = min(start + step, len(valid_galaxies))  # Ensure we don't go out of bounds
    plot_subset(start, end, data_list, model_list, residual_list)


