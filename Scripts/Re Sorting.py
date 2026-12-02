import pandas as pd
from astropy.io import fits
from astropy.table import Table
import numpy as np
from astropy.cosmology import FlatLambdaCDM
import os

# Set up cosmology
cosmos = FlatLambdaCDM(H0=70, Om0=0.3)

# Path to Re file
Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', delimiter='\t')

# UVJ file
uvj_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/uvj_EAZY.dat', delimiter='\t')

# Filters and pixel scale
filters = ['F115W', 'F150W', 'F277W', 'F444W','F814W']
pixel_scale = [0.031, 0.031, 0.063, 0.063] # Arcsec pixel^-1

# Open and extrac LEGA-C coordinates
LEGAC_cat = fits.open('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/LEGA-C/legac_dr3_cat.fits', memmap=True)
LEGAC_cat_table = Table(LEGAC_cat[1].data)

# Filter out double galaxies by LEGAC-ID
unique_ids, indices = np.unique(LEGAC_cat_table['ID'], return_index=True)
LEGAC_cat_table = LEGAC_cat_table[indices]

# Extract ids from results files
ids = []

for filter in filters:
    path = f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/{filter}_Results_Final.dat'
    if not os.path.exists(path):
        continue

    id_df = pd.read_csv(path, delimiter='\t')
    ids.extend(id_df['ID'].dropna().tolist())

id = pd.DataFrame({'ID': pd.unique(ids)})

# Write ids to Re file
Re_df['ID'] = id
Re_df.to_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', sep='\t', index=False)

# Extract redshift
redshift = []
for id in Re_df['ID']:

    # Find id index
    index = np.where(LEGAC_cat_table['ID'] == id)

    # Append redshift
    z = LEGAC_cat_table['Z_SPEC'][index]
    redshift.append(z.value[0])

Re_df['z'] = redshift
Re_df.to_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', sep='\t', index=False)

# Sort half light radius
for i in range(len(filters)):

    if filters[i] =='F814W':
        Re = []
        sigma_Re = []
        for j in range(len(Re_df['ID'])):
            # Check for -99.0 for z
            z = Re_df['z'][j]
            if z == -99.0:
                Re.append(np.nan)
                sigma_Re.append(np.nan)
                continue

            # Extrac id
            id = Re_df['ID'][j]
            # split = tag.split('_')
            # id = float(split[1])

            # Extract value and uncertainty
            index = np.where(LEGAC_cat_table['ID'] == id)

            if len(index) !=0:
                Re_arcsec = LEGAC_cat_table['SERSIC_RE'][index].value[0]
                sigma_Re_arcsec = LEGAC_cat_table['SERSIC_RE_ERR'][index].value[0]

                # Convert to radians
                Re_rad = Re_arcsec * (np.pi / 180) * (1 / 3600)
                sigma_Re_rad = sigma_Re_arcsec * (np.pi / 180) * (1 / 3600)

                # Calculate angular diameter in Mpc and covert to kpc
                d_A = cosmos.angular_diameter_distance(z).value # Mpc
                d_A *= 10**3 # kpc

                # Calculate Re and sigma_Re in kpc
                Re_kpc = Re_rad * d_A
                sigma_Re_kpc = sigma_Re_rad * d_A

                if Re_kpc < 0:
                    Re_kpc = np.nan
                    sigma_Re_kpc = np.nan

            else:
                Re_kpc = np.nan
                sigma_Re_kpc = np.nan

            # Append to list
            Re.append(Re_kpc)
            sigma_Re.append(sigma_Re_kpc)

        # Write to file
        Re_df['F814W'] = Re
        Re_df['sigma_F814W'] = sigma_Re

        # Save file
        Re_df.to_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', sep='\t', index=False)

    else:
        # Open filter file
        path = f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/{filters[i]}_Results_Final.dat'
        Filter_df = pd.read_csv(path, delimiter='\t')

        Re = []
        sigma_Re = []
        for k in range(len(Re_df['ID'])):
            # Check for -99.0 for z
            z = Re_df['z'][k]
            if z == -99.0:
                Re.append(np.nan)
                sigma_Re.append(np.nan)
                continue

            id = Re_df['ID'][k]
            index = np.where(Filter_df['ID'] == id)[0]

            if len(index) != 0:
                # Extract value and uncertainty
                Re_pixel = Filter_df['Re[pixel]'][index].values[0]
                sigma_Re_pixel = Filter_df['sigma_R'][index].values[0]

                # Convert to arcseconds
                Re_arcsec = Re_pixel * pixel_scale[i]
                sigma_Re_arcsec = sigma_Re_pixel * pixel_scale[i]

                # Convert to radians
                Re_rad = Re_arcsec * (np.pi/180) * (1/3600)
                sigma_Re_rad = sigma_Re_arcsec * (np.pi/180) * (1/3600)

                # Calculate angular diameter in Mpc and covert to kpc
                d_A = cosmos.angular_diameter_distance(z).value  # Mpc
                d_A *= 10 ** 3  # kpc

                # Calculate Re in kpc
                Re_kpc = Re_rad * d_A
                sigma_Re_kpc = sigma_Re_rad * d_A

                if Re_kpc < 0:
                    Re_kpc = np.nan
                    sigma_Re_kpc = np.nan

            else:
                Re_kpc = np.nan
                sigma_Re_kpc = np.nan

            # Append to list
            Re.append(Re_kpc)
            sigma_Re.append(sigma_Re_kpc)

        # Write to file
        Re_df[f'{filters[i]}'] = Re
        Re_df[f'sigma_{filters[i]}'] = sigma_Re

        # Save file
        Re_df.to_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', sep='\t', index=False)

Re_df['type'] = 'unknown'
Re_df.to_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', sep='\t', index=False)

for l in range(len(Re_df['ID'])):
    id = Re_df['ID'][l]


    index = np.where(uvj_df['id'] == id)[0]
    if len(index) == 0:
        continue
    galaxy_type = uvj_df['Type'][index[0]]
    Re_df['type'][l] = galaxy_type

Re_df.to_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', sep='\t', index=False)
