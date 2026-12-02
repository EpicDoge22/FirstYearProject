import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess
from mpl_toolkits.axes_grid1 import make_axes_locatable

plt.rcParams.update({
    'axes.titlesize': 14,       # Title of the axes
    'axes.labelsize': 20,       # X and Y axis labels
    'xtick.labelsize': 15,      # X-axis tick labels
    'ytick.labelsize': 15,      # Y-axis tick labels
    'legend.fontsize': 14,      # Legend font size
    'figure.titlesize': 20      # Figure-wide title (e.g., plt.suptitle)
})

# Load data
Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')
uvj_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\uvj_EAZY.dat',
                     delimiter='\t')

# UVJ boundaries
x_less = np.array([-0.2, 0.69, 1.5, 1.5])
y_less = np.array([1.3, 1.3, 2.01, 2.5])

# Constants
gradients = ['grad_2_05', 'grad_1_05', 'grad_2_1']
labels = [r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$',
          r'R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$',
          r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$']

# Merge on galaxy ID
data = pd.merge(Re_df, uvj_df, left_on='ID', right_on='id', how='inner')

# Split by type
data_sf = data[data['type'] == 'starforming']
data_q = data[data['type'] == 'quiescent']

# Want to make UVJ diagram smoothed over colour gradient
# Left 2/0,5
# Middle 1/0.5
# Right 2/1

fig, ax = plt.subplots(1, 3, figsize=(17, 7))

for i in range(3):

    # Extract colours
    # For quiescent galaxies
    x_value_q = data_q['VmJ']
    y_value_q = data_q['UmV']

    # For star-forming galaxies
    x_value_sf = data_sf['VmJ']
    y_value_sf = data_sf['UmV']

    # Extract colour gradient
    z_value_q = data_q[f'{gradients[i]}']
    z_value_sf = data_sf[f'{gradients[i]}']

    # Convert to log10
    z_value_q = np.log10(z_value_q)
    z_value_sf = np.log10(z_value_sf)

    # Smooth over colour gradient
    smooth_q = lowess(z_value_q, np.array(y_value_q), frac=0.6, return_sorted=False)
    smooth_sf = lowess(z_value_sf, np.array(y_value_sf), frac=0.6, return_sorted=False)

    # Make plots
    # Plot galaxies
    sc1 = ax[i].hexbin(x_value_q, y_value_q, C=smooth_q, cmap='Reds', gridsize=20)
    sc2 = ax[i].hexbin(x_value_sf, y_value_sf, C=smooth_sf, cmap='Blues', gridsize=40)

    # Add colourbars
    # fig.subplots_adjust(bottom=0.50)
    divider = make_axes_locatable(ax[i])
    cax1 = divider.append_axes("top", size="3.5%", pad=-1.2)
    cax2 = divider.append_axes("top", size="3.5%", pad=0.001)

    cb1 = fig.colorbar(sc1, orientation='horizontal', cax=cax1, ticks=[])
    cb2 = fig.colorbar(sc2, orientation='horizontal', cax=cax2, ticks=[])
    # cb2.set_label(f'{labels[i]}')

    # Plot boundaries
    ax[i].plot([x_less[0], x_less[1]], [y_less[0], y_less[1]], c='black', linestyle='-')
    ax[i].plot([x_less[1], x_less[2]], [y_less[1], y_less[2]], c='black', linestyle='-')
    ax[i].plot([x_less[2], x_less[3]], [y_less[2], y_less[3]], c='black', linestyle='-')

    # Make axis labels
    ax[i].set_xlabel('V - J')

    if i == 0:
        ax[i].set_ylabel('U - V')

    # Remove y-ticks
    if i != 0:
        ax[i].set_yticklabels([])

    ax[i].set_xlim(xmin=-0.2, xmax=2.5)
    ax[i].set_ylim(ymin=0.25, ymax=2.5)
    ax[i].set_box_aspect(1)
    cb2.ax.text(0.5, 1.05, f"{labels[i]}", fontsize=18,
               transform=ax[i].transAxes, ha='center', va='center',
                bbox=dict(facecolor='white', edgecolor='black', boxstyle='square, pad=0.3'))


plt.tight_layout()
plt.savefig("UVJShaded.pdf", bbox_inches='tight', pad_inches=0.1)
# plt.show()



