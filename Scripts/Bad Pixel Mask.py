import numpy as np
import shutil
from astropy.io import fits
import os

# Open crashed paths
# files = open('../Files/Galfit Crashes.txt')
# lines = files.readlines()

output_path = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'
filters = ['F115W', 'F150W', 'F277W', 'F444W']
# test_galaxies = [
#     'o038_95419', 'o039_236682', 'o121_144958', 'o091_122025', 'o023_208838',
#     'o063_125749', 'o038_96616', 'o086_118377', 'o092_112505', 'o035_181530',
#     'o043_138643', 'o135_38461', 'o058_123142', 'o085_120532', 'o121_142793',
#     'o166_89072', 'o046_132660', 'o015_209935'
# ]

# Loop over paths
# for line in lines:
for filter in filters:
    path = os.path.join(output_path, filter)

    for galaxy in os.listdir(path):
        path = os.path.join(output_path, filter, galaxy)

        if os.path.exists(os.path.join(path, 'BadPixel.fits')):
            continue

        # Open science file
        try:
            file_path = os.path.join(path, 'science.fits')
            hdul = fits.open(file_path)
        except:
            continue

        data = hdul[0].data

        # Extract nan coordinates
        nan_coordinates = np.argwhere(np.isnan(data))
        grid = np.zeros(data.shape)

        # Assign 1 to nan coords
        for coords  in nan_coordinates:
            grid[coords[0], coords[1]] = 1

        # Write to fits file
        hdul_list = fits.HDUList([fits.PrimaryHDU(grid)])
        hdul_list.writeto('BadPixel.fits')

        # Move to relevant directory
        shutil.move('BadPixel.fits', path)



