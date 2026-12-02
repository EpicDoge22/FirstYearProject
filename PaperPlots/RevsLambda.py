import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.nonparametric.smoothers_lowess import lowess
from mpl_toolkits.axes_grid1 import make_axes_locatable
from scipy.stats import bootstrap
from matplotlib.lines import Line2D

plt.rcParams.update({
    'axes.titlesize': 14,  # Title of the axes
    'axes.labelsize': 16,  # X and Y axis labels
    'xtick.labelsize': 15,  # X-axis tick labels
    'ytick.labelsize': 15,  # Y-axis tick labels
    'legend.fontsize': 14,  # Legend font size
    'figure.titlesize': 20  # Figure-wide title (e.g., plt.suptitle)
})

# Read in Re file
Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')

# Parameters for arrays
filters = ['F814W', 'F115W', 'F150W', 'F277W', 'F444W']
wavelengths_obs = [0.814, 1.15, 1.498, 2.771, 4.434]

# Extract parameters
z = Re_df['z']
# ID_cosmos = Re_df['ID']


# Find overlapping stellar mass
Mass = Re_df['StellarMass']

# Set up for quiescent or starforming
quiescent_index = np.where(Re_df['type'] == 'quiescent')[0]
starforming_index = np.where(Re_df['type'] == 'starforming')[0]

# Need to further sort starforming and quiescent galaxies by filter
# Meaning, their sizes need to be brought to rest-frame wavelengths
# lamda_rest = lambda_obs / (1 + z)

fig, ax = plt.subplots(1, 2, figsize=(12, 8))

Re_total_q = []
Re_total_sf = []

lambda_total_q = []
lambda_total_sf = []

# Set borders for axis limit
xmin, xmax = -0.5, 0.6
ymin, ymax = -0.5, 2.0

markers = [".", "v", "^"]

for i in range(2):

    # Set star-forming or quiescent
    # Also set colour
    if i == 0:
        index = starforming_index
        name = 'Star-forming'
        color = 'Blues'
        color2 = 'blue'
    else:
        index = quiescent_index
        name = 'Quiescent'
        color = 'Reds'
        color2 = 'red'

    # Make empty lists for polynomial fit
    Res = []
    lambdas = []
    mass_type = Mass[index]

    # Split into mass bins, each 33%
    Mass_bins = pd.qcut(mass_type, 3, retbins=True)
    mask_low = (mass_type >= Mass_bins[1][0]) & (mass_type < Mass_bins[1][1])
    mask_mid = (mass_type >= Mass_bins[1][1]) & (mass_type < Mass_bins[1][2])
    mask_high = (mass_type >= Mass_bins[1][2])

    masks = [mask_low, mask_mid, mask_high]
    legend_elements = []
    for k, mask in enumerate(masks):
        mass = mass_type[mask.values]

        re_tot = []
        lambda_rest_tot = []

        for p in range(0, 5):
            filter = filters[p]

            re = Re_df[filter][index]
            re = re[mask.values]
            re = np.log10(re)

            z_mass = z[index]
            z_mass = z_mass[mask.values]

            lambda_array = wavelengths_obs[p] * np.ones(len(re))
            lambda_rest_mass = lambda_array / (1 + z_mass)
            lambda_rest_mass = np.log10(lambda_rest_mass)

            re_med = np.mean(re)
            lambda_rest_med_mass = np.mean(lambda_rest_mass)

            re_tot.append(re_med)
            lambda_rest_tot.append(lambda_rest_med_mass)

        ax[i].scatter(lambda_rest_tot, re_tot, color='black', zorder=4, marker=markers[k], s=60)
        ax[i].plot(lambda_rest_tot, re_tot, linestyle='--', color='black', zorder=4)

        legend_elements.append(Line2D([0], [0], color='white', lw=2,
                                      label=rf"{np.round(min(mass),1)} < log(M$_\star$/M$_\odot$) < {np.round(max(mass),1)}",
               marker=markers[k], markerfacecolor=color2, markersize=10))

    # Loop over filters and wavelengths:
    for j in range(0, 5):

        # Calculate rest wavelength and convert to log
        lambda_rest = wavelengths_obs[j] / (1 + z[index])
        lambda_rest = np.log10(lambda_rest)

        # Extract filter
        filter = filters[j]

        # Extract Re and convert to log
        Re = Re_df[filter][index]
        Re = np.log10(Re)

        # Add to lists
        for re, lam in zip(Re.values, lambda_rest.values):
            Res.append(re)
            lambdas.append(lam)

            # Append Re to total Re list for binned data
            if i == 0:
                Re_total_sf.append(re)
                lambda_total_sf.append(lam)

            else:
                Re_total_q.append(re)
                lambda_total_q.append(lam)

        # Extract mass
        mass = Mass[index]

        # Extract chi2_red
        # mass = Re_df[f'StellarMass'][index]

        # Calculate smoothing
        # Only for the first filter
        if j == 0:
            smoothed = lowess(np.array(mass), np.array(Re), frac=0.6, return_sorted=False)
        else:
            smoothed = smoothed

        # Plot Re vs lambda
        sc = ax[i].scatter(lambda_rest, Re, cmap=color, s=10, c=smoothed)

        # Add colour bar
        # Again only the first colour bar is needed
        if j == 0:
            divider = make_axes_locatable(ax[i])
            cax1 = divider.append_axes("top", size="5%", pad=-1.5)
            cb1 = fig.colorbar(sc, orientation='horizontal', cax=cax1)
            # cb1.set_label(r'log(M$_{\star}$/M$_{\odot}$)')
            cb1.ax.text(0.5, 1.095, r'log(M$_{\star}$/M$_{\odot}$)', fontsize=18,
                        transform=ax[i].transAxes, ha='center', va='center',
                        bbox=dict(facecolor='white', edgecolor='black', boxstyle='square, pad=0.3'))

    # Remove nan entries from list
    index = np.where(np.isfinite(Res))[0]
    Res = [Res[i] for i in index]
    lambdas = [lambdas[i] for i in index]

    # Perform polynomial fit
    a, b, c = np.polyfit(lambdas, Res, 2)
    x = np.linspace(-0.4, 0.45, 100)
    line = a * x ** 2 + b * x + c

    # Plot polyfit
    ax[i].plot(x, line, color='dimgrey', linestyle='--')

    # Set plot parameters
    # ax[i].grid()
    # ax[i].set_title(name)
    ax[i].set_xlabel(r'log($\lambda_{\mathrm{rest}} [\mu m]$)')

    legend_elements.insert(0, Line2D([0], [0], color='white', lw=2, label=name,
               marker='o', markerfacecolor=color2, markersize=10))

    ax[i].legend(handles=legend_elements, loc='upper right')

    # Remove y-ticks on second column
    if i == 1:
        ax[i].set_yticklabels([])

    # Only first column set y-label
    if i == 0:
        ax[i].set_ylabel(r'log(R$_{\mathrm{e}}$ [kpc])')
    ax[i].set_xlim(xmin=xmin, xmax=xmax)
    ax[i].set_ylim(ymin=ymin, ymax=ymax)
    ax[i].set_box_aspect(1)

plt.tight_layout()
plt.savefig("RevsLambda.pdf", bbox_inches='tight', pad_inches=0.1)
