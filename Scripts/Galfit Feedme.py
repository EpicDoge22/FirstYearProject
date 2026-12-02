import pandas as pd
import numpy as np
from astropy.io import fits
from astropy.table import Table
import os
import shutil

# Basic arrays
filters = ['F115W', 'F150W', 'F277W', 'F444W']
pixel_scale = [0.031, 0.031, 0.063, 0.063] # Arcsec pixel^-1
# phot_zero_point = [27.22, 26.69, 25.56, 24.59]

# Open priors file
# priors = pd.read_csv('../Files/Galfit Priors.dat', delimiter='\t')
# F115W_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/F115W Results.dat', delimiter='\t')

# Open and extrac LEGA-C coordinates
LEGAC_cat = fits.open('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/LEGA-C/legac_dr3_cat.fits', memmap=True)
LEGAC_cat_table = Table(LEGAC_cat[1].data)

# Filter out double galaxies by LEGAC-ID
unique_ids, indices = np.unique(LEGAC_cat_table['ID'], return_index=True)
LEGAC_cat_table = LEGAC_cat_table[indices]

# Define path
galfit_path = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'

# Create Galfit.feedme file
for i in range(len(filters)):
     filter_path = os.path.join(galfit_path, filters[i])

     for dirname in os.listdir(filter_path):

        # Extract galaxy id
        split = dirname.split('_')
        obs_number = split[0]
        galaxy_id = int(split[1])

        # Check if dir is empty
        dir_path = os.path.join(filter_path, dirname)
        if len(os.listdir(dir_path)) == 0:
             continue

        # Control parameters
        output_file = dirname + '.fits'
        # mag_0 = phot_zero_point[i]
        plate_scale = pixel_scale[i]
        sci_file = os.path.join(filter_path, dirname, 'science_no_bkg.fits')

        try:
            sci_hdul = fits.open(sci_file, memmap=True)
        except:
           continue

        sci_data = sci_hdul[0].data
        ymax, xmax = sci_data.shape

        # Extract priors
        index = np.where(LEGAC_cat_table['ID'] == galaxy_id)[0]

        Re = LEGAC_cat_table['SERSIC_RE'][index][0]
        N = LEGAC_cat_table['SERSIC_N'][index][0]
        Q = LEGAC_cat_table['SERSIC_Q'][index][0]
        Pa = LEGAC_cat_table['SERSIC_PA'][index][0]
        Mag = LEGAC_cat_table['SERSIC_MAG'][index][0]

        # Check for -99.0
        if Re == -99.0:
           Re = 10

        if N == -99.0:
           N = 4

        if Q == -99.0:
           Q = 0.5

        if Pa == -99.0:
            Pa = 45

        if Mag == -99.0:
           Mag = 20

        # Convert Re from arcsec to pixel
        Re = Re / pixel_scale[i]

        # Open and split lines
        galfit = open('../Files/Galfit.feedme', 'r+')
        galfit_data = galfit.read()
        galfit_split_lines = galfit_data.split('\n')

        # Assign parameters
        B = galfit_split_lines[3].split(' ')
        H = galfit_split_lines[9].split(' ')
        # J = galfit_split_lines[11].split(' ')
        K = galfit_split_lines[12].split(' ')

        # Replace parameters
        B[1] = str(galaxy_id) + '.fits'
        H[2] = str(xmax)
        H[4] = str(ymax)
        # J[1] = str(phot_zero_point[i])
        K[1] = str(pixel_scale[i])
        K[2]= str(pixel_scale[i])

        # Assign priors
        one_1 = galfit_split_lines[20].split(' ')
        three_1 = galfit_split_lines[21].split(' ')
        four_1 = galfit_split_lines[22].split(' ')
        five_1 = galfit_split_lines[23].split(' ')
        nine_1 = galfit_split_lines[24].split(' ')
        ten_1 = galfit_split_lines[25].split(' ')

        print(dir_path)

        # Replace priors
        one_1[1] = str(xmax/2)
        one_1[3] = str(ymax/2)
        three_1[1] = str(Mag)
        four_1[1] = str(Re)
        five_1[1] = str(N)
        nine_1[1] = str(Q)
        ten_1[1] = str(Pa)

        # Join to make file lines
        B = ' '.join(B)
        H = ' '.join(H)
        # J = ' '.join(J)
        K = ' '.join(K)

        one_1 = ' '.join(one_1)
        three_1 = ' '.join(three_1)
        four_1 = ' '.join(four_1)
        five_1 = ' '.join(five_1)
        nine_1 = ' '.join(nine_1)
        ten_1 = ' '.join(ten_1)

        # Replace file lines
        galfit_split_lines[3] = B
        galfit_split_lines[9] = H
        # galfit_split_lines[11] = J
        galfit_split_lines[12] = K

        galfit_split_lines[20] = one_1
        galfit_split_lines[21] = three_1
        galfit_split_lines[22] = four_1
        galfit_split_lines[23] = five_1
        galfit_split_lines[24] = nine_1
        galfit_split_lines[25] = ten_1


        # Make pixel mask parameter if Badpixel.fits exitst
        if os.path.exists(os.path.join(dir_path, 'BadPixel.fits')):
           F = galfit_split_lines[7].split(' ')
           F[1] = 'BadPixel.fits'
           F = ' '.join(F)
           galfit_split_lines[7] = F

        galfit_data_new = '\n'.join(galfit_split_lines)
        filename = dirname + '.feedme'
        galfit = open(filename, 'w')
        galfit.write(galfit_data_new)
        galfit.close()

        if os.path.exists(os.path.join(dir_path, filename)):
           os.remove(os.path.join(dir_path, filename))

        shutil.move(dirname + '.feedme', dir_path)
