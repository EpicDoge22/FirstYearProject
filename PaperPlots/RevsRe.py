import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess
from mpl_toolkits.axes_grid1 import make_axes_locatable

plt.rcParams.update({
    'axes.titlesize': 14,       # Title of the axes
    'axes.labelsize': 16,       # X and Y axis labels
    'xtick.labelsize': 15,      # X-axis tick labels
    'ytick.labelsize': 15,      # Y-axis tick labels
    'legend.fontsize': 14,      # Legend font size
    'figure.titlesize': 20      # Figure-wide title (e.g., plt.suptitle)
})

# Read in Re.dat file
Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')


# Parameters for arrays
filters = ['F814W', 'F115W', 'F150W', 'F277W', 'F444W']

# Extract parameters
Mass = Re_df['StellarMass']
ID_cosmos = Re_df['ID']


# Find overlapping stellar mass


# Set up for quiescent or starforming
quiescent_index = np.where(Re_df['type'] == 'quiescent')[0]
starforming_index = np.where(Re_df['type'] == 'starforming')[0]

# Want to make 2x4 plots of Re vs Re
# Top row is star-forming galaxies
# Bottom row is quiescent galaxies

fig, ax = plt.subplots(2, 4, figsize=(16, 8), tight_layout=True)

for i in range(2):
    for j in range(4):

        # Say if star-forming or quiescent
        # Also set colour
        if i == 0:
            index = starforming_index
            color = 'blue'
            label = 'Star-forming'
        else:
            index = quiescent_index
            color = 'red'
            label = 'Quiescent'

        # Extract filters for the axis
        # Redder filter on y-axis
        x_filter = filters[j]
        y_filter = filters[j + 1]

        # Extract axis values
        x_values = Re_df[x_filter][index]
        y_values = Re_df[y_filter][index]

        # Convert to log values
        x_values = np.log10(x_values)
        y_values = np.log10(y_values)

        # Extract mass values
        z_values = [Mass[i] for i in index]

        # Smooth over mass
        smooth = lowess(z_values, y_values, frac=0.6, return_sorted=False)

        # Set borders for axis limit
        xmin, xmax = -0.5, 2.0
        ymin, ymax = -0.5, 2.0

        # Make plot
        sc = ax[i, j].scatter(x_values, y_values, color=color, alpha=0.5, label=label) #c=smooth, cmap=color) #
        ax[i, j].plot([xmin, xmax], [ymin, ymax], linestyle='--', color='black')
        ax[i, j].set_xlim(xmin=xmin, xmax=xmax)
        ax[i, j].set_ylim(ymin=ymin, ymax=ymax)

        # Only add label to first column
        if j == 0:
            ax[i, j].legend(loc='upper left')

        # Remove x-ticks labels on top row
        if i == 0:
            ax[i, j].set_xticklabels([])

        # Remove y-ticks for columns 1-3
        if j != 0:
            ax[i, j].set_yticklabels([])

        # Only set x-label for bottom row
        if i == 1:
            ax[i, j].set_xlabel(f'Log({x_filter} R$_\mathrm{{e}}$ [kpc])')

        ax[i, j].set_ylabel(f'Log({y_filter} R$_\mathrm{{e}}$ [kpc])')
        # ax[i, j].grid()
        ax[i, j].set_box_aspect(1)


plt.tight_layout()
plt.show()
