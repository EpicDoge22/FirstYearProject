from astropy.io import fits
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import pandas as pd
import math

from matplotlib.colors import LogNorm

files = pd.read_csv('../Files/Missing Galaxies.txt')

# for i in range(len(files['File'])):
#     if files['Usability'][i] == 'Usable':
#         continue
#     # Split file name
#     split = files['File'][i].split('_')
#     filterer = split[0]
#
#     # Open file
#     filepath = '/net/wasabi/data2/legac/NIRCam_cutouts/' + filterer + '/' + str(files['File'][i]) + '.fits'
#     hdul = fits.open(filepath)
#     sci = hdul[1].data
#
#     plt.imshow(sci, origin='lower', norm=LogNorm())
#     plt.show()


### 1. 50% nan filter ###
# files['Usability'] = " "
# files['Reason'] = ' '
#
# for k in range(len(files['File'])):
#     # Split file name
#     split = files['File'][k].split('_')
#     filterer = split[0]
#
#     # Open file
#     filepath = '/net/wasabi/data2/legac/NIRCam_cutouts/' + filterer + '/' + str(files['File'][k]) + '.fits'
#     hdul = fits.open(filepath)
#     sci = hdul[1].data
#
#     # Set parameters
#     count = 0
#     dim = sci.shape
#
#     # Loop over entries and count nan entries
#     for i in range(dim[0]):
#         for j in range(dim[1]):
#             if math.isnan(sci[i][j]):
#                 count +=1
#
#     frac = count / sci.size
#
#     # Determine usability
#     if frac <0.5:
#         files.at[k, 'Usability'] = "Usable "
#     else:
#         files.at[k, 'Usability'] = "Not Usable"
#         files.at[k, 'Reason'] = ">50% NaN"

#### 2. Central Coord Value = nan filter ###
# for i in range(len(files['File'])):
#
#     # Skip over already filtered files
#     if files['Usability'][i] == 'Not Usable':
#         continue
#
#     # Split file name
#     split = files['File'][i].split('_')
#     filterer = split[0]
#
#     # Set image dimensions
#     if filterer == 'F115W' or filterer == 'F150W':
#         dim = 320
#     elif filterer == 'F277W' or filterer == 'F444W':
#         dim = 160
#
#     # Open File
#     filepath = '/net/wasabi/data2/legac/NIRCam_cutouts/' + filterer + '/' + str(files['File'][i]) + '.fits'
#     hdul = fits.open(filepath)
#     sci = hdul[1].data
#
#     # Check value at central pixels
#     central = int(dim / 2)
#
#     if central > sci.shape[0] or central > sci.shape[1]:
#          files.at[i, 'Usability'] = "Not Usable "
#          files.at[i, 'Reason'] = "Central Pixel is NaN"
#     else:
#          files.at[i, 'Usability'] = "Usable"
#
# # Save csv file
# files.to_csv('Missing Galaxies.txt', index=False)