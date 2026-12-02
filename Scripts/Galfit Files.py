import math
import os
import stpsf
from astropy.io import fits
import shutil
import numpy as np

filters = ['F115W', 'F150W', 'F277W', 'F444W']
input_dirpath = '/net/wasabi/data2/legac/NIRCam_cutouts'
output_dirpath = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'

for i in filters:
    filepath = os.path.join(input_dirpath, i)

    for file_name in os.listdir(filepath):

        # Define file path to cut-out files
        file = os.path.join(filepath, file_name)


        # Extract galaxy id from cut-out name
        split1 = file_name.split('.')
        split2 = split1[0].split('_')
        obs_number = split2[1]
        galaxy_id = split2[2]
        tag = f'{obs_number}_{galaxy_id}'

        # Define output path
        output_path = os.path.join(output_dirpath, i, tag)

        # Open fits
        hdul = fits.open(file)
        # hdul.info()
        sci = hdul[1].data
        err = hdul[2].data
        ny, nx = sci.shape

        # Exclude files with uneven size
        if ny!=nx:
            continue

        # Exclude file if >50% is nan
        N_nan = np.isnan(sci).sum()
        nan_fraction = N_nan/sci.size

        if nan_fraction > 0.5:
            continue

        # Create directory
        os.mkdir(output_path)

        # Simulate PSF
        # try:
        #     inst = stpsf.setup_sim_to_match_file(hdul)
        #     if nx%2==0:
        #         psf_location = (nx/2 + 1, ny/2 + 1)
        #     else:
        #         psf_location = (nx/2 + 0.5, ny/2 + 0.5)
        #     box_size = (nx,ny)
        #     inst.detector_position = psf_location
        #     sim_psf = inst.calc_psf(fov_pixels=box_size, oversample=9)
        #     sim_psf.info()
        #     galfit_psf = sim_psf[3].data
        #
        # except:
        #     continue


        if os.path.exists(os.path.join(output_path, 'psf.fits')):
            os.remove(os.path.join(output_path, 'psf.fits'))

        # Total hdu list
        sci_hdulist = fits.HDUList([fits.PrimaryHDU(sci)])
        err_hdulist = fits.HDUList([fits.PrimaryHDU(err)])
        # psf_hdulist = fits.HDUList([fits.PrimaryHDU(galfit_psf)])

        # Create fits file
        sci_hdulist.writeto('science.fits', overwrite=True)
        err_hdulist.writeto('error.fits', overwrite=True)
        # psf_hdulist.writeto('psf.fits', overwrite=True)

        # Move file to correct directory
        shutil.move('science.fits',output_path)
        shutil.move('error.fits', output_path)
        shutil.copy(f'/net/wasabi/data2/nkaijser/Galfit/Testing/10 arcseconds cut-out/Without Constraints/{i}/o015_209935/psf.fits', output_path)
        # shutil.move('psf.fits',output_path)
