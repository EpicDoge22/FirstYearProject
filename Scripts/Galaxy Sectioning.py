import os
import shutil
import warnings
import numpy as np
from astropy.io import fits
from astropy.table import Table
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
from astropy.nddata.utils import Cutout2D, NoOverlapError
from astropy import units as u
import pandas as pd

# Suppress all FITS related warnings
warnings.simplefilter('ignore')

# Filter list
filters = ['F115W', 'F150W', 'F277W', 'F444W']

# Test galaxy List
test_galaxies = [
    'o038_95419', 'o039_236682', 'o121_144958', 'o091_122025', 'o023_208838',
    'o063_125749', 'o038_96616', 'o086_118377', 'o092_112505', 'o035_181530',
    'o043_138643', 'o135_38461', 'o058_123142', 'o085_120532', 'o121_142793',
    'o166_89072', 'o046_132660', 'o015_209935'
]

test_legac_id = [95419, 236682, 144958, 122025, 208838, 125749, 96616, 118377, 112505,
                 181530, 138643, 38461, 123142, 120532, 142793, 89072, 132660, 209935]

obs_id = ['o038', 'o039', 'o121', 'o091', "o023", 'o063', 'o086', 'o092',
          'o035', 'o043', 'o135', 'o058', 'o085', 'o166', 'o046', 'o015' ]

# Define cut_out dimension in arcsec
dimension = u.Quantity([10,10], u.arcsec)

# Open and extrac LEGA-C coordinates
LEGAC_cat = fits.open('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/LEGA-C/legac_dr3_cat.fits', memmap=True)
LEGAC_cat_table = Table(LEGAC_cat[1].data)

# Filter out double galaxies by LEGAC-ID
unique_ids, indices = np.unique(LEGAC_cat_table['ID'], return_index=True)
LEGAC_cat_table = LEGAC_cat_table[indices]

# Assign RA, DEC and LEGAC-id
# LEGAC_RA = LEGAC_cat_table['RA']
# LEGAC_DEC = LEGAC_cat_table['DEC']
# LEGAC_id = LEGAC_cat_table['ID']

header = ['ID', 'RA', 'DEC' , 'mag', 'dmag' , 're', 'dre', 'n', 'dn', 'q', 'dq', 'PA', 'dPA']
suspense_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/suspense.dat', delimiter=' ', header=None, names=header)

LEGAC_RA = suspense_df['RA']
LEGAC_DEC = suspense_df['DEC']
LEGAC_id = suspense_df['ID']


for i in filters:
    # Loop over all files in directory
    server_path = '/net/wasabi/data2/cosmos_web/NIRCam/'+ str(i)
    for dir_name in os.listdir(server_path):
        file_path = os.path.join(server_path, dir_name, f"{dir_name}_i2d.fits")
        split_dir_name = dir_name.split('_')[0]
        observation_number = split_dir_name.split('-')[1]

        # if not observation_number=='o046':
        #     continue

        # Open JWST .fits file
        JWST_hdul = fits.open(file_path, memmap=False)
        JWST_primaryhdu = JWST_hdul[0]
        JWST_hdrtab = JWST_hdul[8].data
        JWST_asdf = JWST_hdul[9].data

        # World coordinate conversion
        wcs = WCS(JWST_hdul[1].header)

        # Pixel dimension
        ny, nx = JWST_hdul[1].data.shape

        # Convert LEGA-C coordinates to pixel values
        LEGAC_sky_coords = SkyCoord(ra=LEGAC_RA, dec=LEGAC_DEC, unit='deg', frame='icrs')
        RA_LEGAC_pixel_coords, DEC_LEGAC_pixel_coords = wcs.world_to_pixel(LEGAC_sky_coords)

        # Extract overlap LEGAC with image
        for j in range(len(RA_LEGAC_pixel_coords)):
            if not 0 < RA_LEGAC_pixel_coords[j] < nx or not 0 < DEC_LEGAC_pixel_coords[j] < ny:
                RA_LEGAC_pixel_coords[j] = np.nan
                DEC_LEGAC_pixel_coords[j] = np.nan

        # Convert LEGAC-C coordinates to pixel values for the cut-outs
        LEGAC_id_overlap = LEGAC_id[np.where(~np.isnan(RA_LEGAC_pixel_coords))]
        LEGAC_RA_overlap = LEGAC_RA[np.where(~np.isnan(RA_LEGAC_pixel_coords))]
        LEGAC_DEC_overlap = LEGAC_DEC[np.where(~np.isnan(DEC_LEGAC_pixel_coords))]

        LEGAC_sky_coords = SkyCoord(ra=LEGAC_RA_overlap, dec=LEGAC_DEC_overlap, unit='deg', frame='icrs')
        RA_LEGAC_pixel_coords, DEC_LEGAC_pixel_coords = wcs.world_to_pixel(LEGAC_sky_coords)

        # Make cut-outs of galaxies
        for k in range(len(LEGAC_RA_overlap)):
            try:
                sci = Cutout2D(JWST_hdul['SCI'].data, position=(RA_LEGAC_pixel_coords[k], DEC_LEGAC_pixel_coords[k]), size=dimension, wcs=wcs)
                err = Cutout2D(JWST_hdul['ERR'].data, position=(RA_LEGAC_pixel_coords[k], DEC_LEGAC_pixel_coords[k]), size=dimension, wcs=wcs)
                # con = Cutout2D(JWST_hdul['CON'].data, position=(RA_LEGAC_pixel_coords[k], DEC_LEGAC_pixel_coords[k]), size=dimension, wcs=wcs)
                wht = Cutout2D(JWST_hdul['WHT'].data, position=(RA_LEGAC_pixel_coords[k], DEC_LEGAC_pixel_coords[k]), size=dimension, wcs=wcs)
                var_poisson = Cutout2D(JWST_hdul['VAR_POISSON'].data, position=(RA_LEGAC_pixel_coords[k], DEC_LEGAC_pixel_coords[k]), size=dimension, wcs=wcs)
                var_rnoise = Cutout2D(JWST_hdul['VAR_RNOISE'].data, position=(RA_LEGAC_pixel_coords[k], DEC_LEGAC_pixel_coords[k]), size=dimension, wcs=wcs)
                var_flat = Cutout2D(JWST_hdul['VAR_FLAT'].data, position=(RA_LEGAC_pixel_coords[k], DEC_LEGAC_pixel_coords[k]), size=dimension, wcs=wcs)

            except NoOverlapError as e:
                continue

            # New cut-out file name
            new_file_name = str(i) + '_' + str(observation_number) + '_' + str(int(LEGAC_id_overlap[k])) + '.fits'  #'segmap.fits'

            # Define out-put path
            cut_out_directory = ('/net/wasabi/data2/nkaijser/Galfit/Testing/10 arcseconds cut-out/Suspense/' + str(i) + '/' + str(observation_number) +
                                 '_' + str(int(LEGAC_id_overlap[k])))
            if not os.path.exists(cut_out_directory):
                os.mkdir(cut_out_directory)

            if os.path.exists(cut_out_directory):

                # Define fits hdus
                sci_hdu = fits.ImageHDU(sci.data, name='SCI')
                err_hdu = fits.ImageHDU(err.data, name='ERR')
                # con_hdu = fits.ImageHDU(con.data, name='CON')
                wht_hdu = fits.ImageHDU(wht.data, name='WHT')
                var_poisson_hdu = fits.ImageHDU(var_poisson.data, name='VAR_POISSON')
                var_rnoise_hdu = fits.ImageHDU(var_rnoise.data, name='VAR_RNOISSE')
                var_flat_hdu = fits.ImageHDU(var_flat.data, name='VAR_FLAT')
                hdrtab_hdu = fits.BinTableHDU(JWST_hdrtab, name='HDRTAB')
                asdf_hdu = fits.BinTableHDU(JWST_asdf, name='ASDF')

                # Total hdu list
                hdulist = fits.HDUList([JWST_primaryhdu, sci_hdu, asdf_hdu, err_hdu,
                                         wht_hdu, var_poisson_hdu, var_rnoise_hdu,var_flat_hdu, hdrtab_hdu, asdf_hdu])

                # Create fits file
                hdulist.writeto(new_file_name, overwrite=True)

                # Move file to correct directory
                shutil.move(new_file_name, cut_out_directory)
            else:
                continue