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

plt.rcParams.update({
    'axes.titlesize': 25,       # Title of the axes
    'axes.labelsize': 23,       # X and Y axis labels
    'xtick.labelsize': 19,      # X-axis tick labels
    'ytick.labelsize':19,      # Y-axis tick labels
    'legend.fontsize': 17,      # Legend font size
    'figure.titlesize': 30      # Figure-wide title (e.g., plt.suptitle)
})

# Set up cosmology
cosmos = FlatLambdaCDM(H0=70, Om0=0.3)

# Open file to find redshifts
Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re.dat', delimiter='\t')

# Set up basic paramters
pixel_scale = np.array([0.031, 0.031, 0.063, 0.063])  # Arcsec/pixel
phot_zero_point = [27.22, 26.69, 25.56, 24.59]  # JWST ZPs
pixel_scale_sr = pixel_scale * pixel_scale / (4.25*10**10)
filters = ['F115W', 'F150W', 'F277W', 'F444W']
galfit_file_path = '/net/wasabi/data2/nkaijser/Galfit/Testing/10 arcseconds cut-out/With Constraints'

# Galaxy list
galaxies = ['o039_236682','o091_122025', 'o023_208838']#, 'o063_125749', 'o086_118377', 'o058_123142', ]




# Loop over filters
for i in range(len(filters)):
    # Create default arrays
    science_list_1, science_list_2, model_list_1, model_list_2, growth_curve_list_1 = [], [], [], [], []
    growth_curve_list_2, Re_int_list_1, Re_int_list_2, sma_list_1, sma_list_2 = [], [], [], [], []
    error_list_1, error_list_2, valid_galaxies, sma_model_list_1, sma_model_list_2 = [], [], [], [], []
    F_half_list_1, F_half_list_2 = [], []

    # Create path to filter directory
    galfit_path_2 = os.path.join(galfit_file_path, filters[i])

    # Open relevant galfit results file
    Filter_1_df = pd.read_csv(
        f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/{filters[i]} Results Single Median.dat',
        delimiter='\t')

    # Loop over galaxy files
    for j in os.listdir(galfit_path_2):

        if j not in galaxies:
            continue

        # Find index of galaxy for redshift
        z_index = np.where(j == Re_df['galaxy_id'])[0]
        z = Re_df['z'][z_index].values[0]

        # Skip over galaxies with undefined redshift
        if z==-99.0:
            continue

        # Create path to file
        galfit_path_3 = os.path.join(galfit_path_2, j)

        # Extract galaxy id
        id = j.split('_')[-1]

        # Open singel and double component files
        file_1_component = os.path.join(galfit_path_3, f'{id}_single_median.fits')

        # Skip over galaxies for which one of the two files don't exist
        if not os.path.exists(file_1_component):
            continue

        # Open fits files
        hdu_1 = fits.open(file_1_component)

        # Extract science, single and double component model
        science = hdu_1[1].data
        model_1 = hdu_1[2].data

        # Extract image dimensions
        xdim, ydim = np.shape(science)

        # Rescale pixel values from MJy/sr to MJy/pixel
        science *= pixel_scale_sr[i]
        model_1 *= pixel_scale_sr[i]

        # FInd galaxy index for results
        filter_index_1 = np.where(j==Filter_1_df['galaxy_id'])[0]

        # Extract relevant parameters for geometry
        # non-bkg fitted     Single component
        x_1, y_1 = Filter_1_df['x'][filter_index_1].values, Filter_1_df['y'][filter_index_1].values
        Re_1 = Filter_1_df['Re [pixel]'][filter_index_1].values
        # Q_1 = Filter_1_df['Q'][filter_index_1].values[0]
        Pa_1 = Filter_1_df['Pa [deg]'][filter_index_1].values[0]

        # Filter so single value for non-bkg fitted
        x_closest_index = np.argmin(np.abs(x_1 - xdim/2))
        y_closest_index = np.argmin(np.abs(y_1 - ydim/2))
        x_1 = x_1[x_closest_index]
        y_1 = y_1[y_closest_index]
        if np.average(Re_1) < xdim:
            Re_1 = np.average(Re_1)
        else:
            Re_1 = np.min(Re_1)


        # Set up elliptical geometries
        geometry1 = EllipseGeometry(x0=x_1, y0=y_1, sma=Re_1, eps=0.5, pa=np.radians(90 + Pa_1))


        # Fit isophotes
        ellipse_science_1 = Ellipse(science, geometry1)
        ellipse_model_1 = Ellipse(model_1, geometry1)


        try:
            isolist_science_1 = ellipse_science_1.fit_image()
            isolist_model_1 = ellipse_model_1.fit_image()

            # Extract intensities
            intens_science_1 = isolist_science_1.intens
            intense_science_error_1 = isolist_science_1.int_err
            intens_model_1 = isolist_model_1.intens

            # Convert to surface brightness, minding conversion
            mu_science_1 = -6.10 - 2.5 * np.log10(intens_science_1/(pixel_scale[i]**2))
            mu_model_1 = -6.10 - 2.5 * np.log10(intens_model_1/(pixel_scale[i]**2))
            mu_error_1 = (2.5/np.log(10)) * (intense_science_error_1/intens_science_1)

            # Extract the radii and convert to kpc
            d_A = cosmos.angular_diameter_distance(z).to(u.kpc) #kpc

            # Extract sma and convert to arcseconds
            sma_science_1 = isolist_science_1.sma * pixel_scale[i] * u.arcsec
            sma_model_1 = isolist_model_1.sma * pixel_scale[i] * u.arcsec

            # Convert to radians
            sma_science_1 = sma_science_1.to(u.radian)
            sma_model_1 = sma_model_1.to(u.radian)

            # Convert to kpc
            sma_science_1 = (sma_science_1 * d_A).to(u.kpc, u.dimensionless_angles())
            sma_model_1 = (sma_model_1 * d_A).to(u.kpc, u.dimensionless_angles())

            sma_science_1 = sma_science_1.value
            sma_model_1 = sma_model_1.value


            # Append to arrays
            science_list_1.append(mu_science_1)
            model_list_1.append(mu_model_1)
            sma_list_1.append(sma_science_1)
            sma_model_list_1.append(sma_model_1)
            error_list_1.append(mu_error_1)
            valid_galaxies.append(j)

        except:
            continue


    galaxies_per_fig = 3  # Show 3 galaxies per figure

    # Split the valid galaxies into chunks of 3
    for start in range(0, len(valid_galaxies), galaxies_per_fig):
        subset_galaxies = valid_galaxies[start:start + galaxies_per_fig]

        # Create a new figure with 3 rows and 3 columns
        fig, axes = plt.subplots(4, len(subset_galaxies), figsize=(12,14), gridspec_kw={'height_ratios': [4, 4, 4, 4]})

        if len(subset_galaxies) == 1:
            axes = np.expand_dims(axes, axis=0)  # Ensure indexing works if there's only 1 galaxy
        elif len(subset_galaxies) == 2:
            axes = np.vstack([axes, np.zeros((1, 2), dtype=object)])  # Fill with dummy row

        for l, galaxy_index in enumerate(range(start, start + len(subset_galaxies))):
            # Extract galaxy id
            galaxy = valid_galaxies[galaxy_index]

            # Get Galfit residuals
            id = galaxy.split('_')[-1]
            file_path_single = f'/net/wasabi/data2/nkaijser/Galfit/Testing/10 arcseconds cut-out/With Constraints/{filters[i]}/{galaxy}/{id}_single_median.fits'

            hdu_single = fits.open(file_path_single)

            data1 = hdu_single[1].data
            model1 = hdu_single[2].data
            res1 = hdu_single[3].data

            # res1 *= pixel_scale[i]

            mean1, median1, std1 = sigma_clipped_stats(data1, sigma=3.0)
            mean2, median2, std2 = sigma_clipped_stats(model1, sigma=3.0)
            mean3, median3, std3 = sigma_clipped_stats(res1, sigma=3.0)

            factor = 3.0
            norm1 = Normalize(vmin=-factor * std1, vmax=factor * std1)
            norm2 = Normalize(vmin=-factor * std2, vmax=factor * std2)
            norm3 = Normalize(vmin=-factor * std3, vmax=factor * std3)

            # Extract data
            science_1 = science_list_1[galaxy_index]
            model_1 = model_list_1[galaxy_index]
            error_1 = error_list_1[galaxy_index]
            sma_1 = sma_list_1[galaxy_index]
            sma_model_plot_1 = sma_model_list_1[galaxy_index]

            axes[0, l].imshow(data1, origin='lower', cmap='gray_r', norm=norm1)
            axes[0, l].set_title(f'ID:{galaxy.split('_')[1]}')

            axes[1, l].imshow(model1, origin='lower', cmap='gray_r', norm=norm1)

            axes[2, l].imshow(res1, origin='lower', cmap='gray_r', norm=norm1)


            axes[3, l].errorbar(x=sma_1, y=science_1, yerr=np.abs(error_1), fmt='o', markersize=4, label='Data', color='black')
            axes[3, l].plot(sma_model_plot_1, model_1, label='Model', color='red')
            # axes[3, l].set_box_aspect(1)

            try:
                axes[3, l].set_ylim(top=max(science_1) + 0.5)
            except:
                pass
            axes[3, l].set_xscale('log')
            axes[3, l].invert_yaxis()
            axes[3, l].legend(loc='upper right', markerscale=3)
            axes[3, l].grid()
            axes[3, l].set_xlabel('R [kpc]')
            # axes[3, l].set_box_aspect(1/3)

            if l==0:
                axes[0, l].set_ylabel(f'Data')
                axes[1, l].set_ylabel(f'Model')
                axes[2, l].set_ylabel(f'Residual')
                axes[3, l].set_ylabel(r'$\mu$ [mag arcsec$^{-2}$]')
                # axes[3, l].set_title('Light Curves')


        fig.suptitle(f'{filters[i]}', fontsize=20)
        plt.tight_layout()
        plt.show()


