import shutil

from astropy.io import fits
from matplotlib import pyplot as plt
from matplotlib.colors import LogNorm
from photutils.background import SExtractorBackground, Background2D, MedianBackground
import os
import pandas as pd

path = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'
filters = ['F277W', 'F444W', 'F115W', 'F150W']


for i in filters:
    path_2 = os.path.join(path, i)

    for dirname in os.listdir(path_2):

        # Define path to science file
        sci_path = os.path.join(path_2, dirname, 'science.fits')

        if not os.path.exists(sci_path):
            continue


        # Open files and assign data
        hdul_sci = fits.open(sci_path)
        sci_data = hdul_sci[0].data

        # Estimate Background
        bkg_estimator =  MedianBackground()
        bkg = Background2D(sci_data, (50,50), filter_size=(3,3), bkg_estimator=bkg_estimator)

        # Background subtraction
        sci_subtracted = sci_data - bkg.background

        # Save to science file
        sci_hdu = fits.HDUList([fits.PrimaryHDU(sci_subtracted)])
        sci_hdu.writeto('science_no_bkg.fits', overwrite=True)

        # Move to correct directory
        shutil.move('science_no_bkg.fits', os.path.join(path_2, dirname))


