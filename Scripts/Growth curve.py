from astropy.io import fits
from photutils.isophote import EllipseGeometry, Ellipse
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
import numpy as np
import pandas as pd
from astropy.cosmology import FlatLambdaCDM
import astropy.units as u
from astropy.stats import sigma_clipped_stats
import os

# Set up cosmology
cosmos = FlatLambdaCDM(H0=70, Om0=0.3)

# Open file to find redshifts
Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re.dat', delimiter='\t')
Re_int_df = pd.read_csv("/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re_int.dat", delimiter='\t')

# Set up basic paramters
pixel_scale = np.array([0.031, 0.031, 0.063, 0.063])  # Arcsec/pixel
phot_zero_point = [27.22, 26.69, 25.56, 24.59]  # JWST ZPs
pixel_scale_sr = pixel_scale * pixel_scale / (4.25*10**10)
filters = ['F115W', 'F150W', 'F277W', 'F444W']
galfit_file_path = '/net/wasabi/data2/nkaijser/Galfit/Testing/10 arcseconds cut-out'

#{id}_no_psf.fits

for i in range(len(filters)):
    filter_path = os.path.join(galfit_file_path, filters[i])
    filter_df = pd.read_csv(f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/{filters[i]} Results Two Models.dat', delimiter='\t')

    for galaxy in os.listdir(filter_path):

        z_index = np.where(galaxy == Re_df['galaxy_id'])[0]
        z = Re_df['z'][z_index].values[0]

        # Skip over galaxies with undefined redshift
        if z==-99.0:
            continue

        # Create path to file
        galaxy_path = os.path.join(filter_path, galaxy)

        # Open no psf files
        id = galaxy.split('_')[1]
        no_psf_file = os.path.join(galaxy_path, f'{id}_no_psf.fits')

        # Skip over galaxies with no model
        if not os.path.exists(no_psf_file):
            continue

        # Open fits files
        hdu = fits.open(no_psf_file)

        # Extract model data
        data = hdu[0].data

        # Extract image dimensions
        xdim, ydim = np.shape(data)

        # Rescale pixel values
        data *= pixel_scale_sr[i]

        # Find fitted Re and Pa
        filter_index = np.where(galaxy==filter_df['galaxy_id'])[0]
        x, y = filter_df['x'][filter_index].values, filter_df['y'][filter_index].values
        sma = filter_df['Re [pixel]'][filter_index].values[0]
        Pa = filter_df['Pa [deg]'][filter_index].values[0]

        # Filter to single value
        x_closest_index = np.argmin(np.abs(x - xdim/2))
        y_closest_index = np.argmin(np.abs(y - ydim/2))
        x = x[x_closest_index]
        y = y[y_closest_index]
        if np.average(sma) < xdim:
            sma = np.average(sma)
        else:
            sma = np.min(sma)

        # Set up ellipse geometries
        geometry = EllipseGeometry(x0=xdim/2, y0=ydim/2, sma=sma, eps=0.5, pa=np.radians(90+Pa))

        # Fit isophotes
        ellipse = Ellipse(data, geometry)

        # Account for possible crahes
        try:
            isolist = ellipse.fit_image()
        except:
            continue

        # Extract growth curve
        growth_curve = isolist.tflux_e

        # Account for when fit is not possible
        if len(growth_curve)==0:
            continue

        # Extract semi major axes
        sma = isolist.sma * pixel_scale[i] * u.arcsec

        # Convert to radians
        sma = sma.to(u.radian)

        # Convert to kpc
        d_A = cosmos.angular_diameter_distance(z).to(u.kpc)
        sma = (sma * d_A).to(u.kpc, u.dimensionless_angles())
        sma = sma.value

        # Find Re
        F_half = growth_curve[-1]/2
        Re = np.interp(F_half, growth_curve, sma)

        # Plot growth curve
        plt.plot(sma, growth_curve, label='growth curve')
        plt.axhline(F_half, ls='--')
        plt.axvline(Re, ls='--', label=f'Re={np.round(Re, 4)} kpc')
        plt.xlabel('R [kpc]')
        plt.ylabel('Flux [-]')
        plt.title(f'{galaxy} in {filters[i]}')
        plt.grid()
        plt.legend()
        plt.show()

        # Save Re to data frame
#         Re_index = np.where(galaxy==Re_int_df['galaxy_id'])[0]
#         Re_int_df[filters[i]][Re_index] = Re
#
# # Save Re_int.dat file
# Re_int_df.to_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re_int_20arcs_full_bkg.dat', sep='\t', index=False)