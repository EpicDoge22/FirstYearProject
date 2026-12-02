import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess
from mpl_toolkits.axes_grid1 import make_axes_locatable

plt.rcParams.update({
    'axes.titlesize': 14,  # Title of the axes
    'axes.labelsize': 18,  # X and Y axis labels
    'xtick.labelsize': 16,  # X-axis tick labels
    'ytick.labelsize': 16,  # Y-axis tick labels
    'legend.fontsize': 14,  # Legend font size
    'figure.titlesize': 20  # Figure-wide title (e.g., plt.suptitle)
})

# Read in Re file
Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')


# Extract parameters
z = Re_df['z']
ID_cosmos = Re_df['ID']


# Find overlapping stellar mass and age
Mass = Re_df['StellarMass']
Age = Re_df['Age']


# Set up for quiescent or starforming
quiescent_index = np.where(Re_df['type'] == 'quiescent')[0]
starforming_index = np.where(Re_df['type'] == 'starforming')[0]

# Parameters for arrays
filters = ['F814W', 'F115W', 'F150W', 'F277W', 'F444W']
gradients = ['grad_2_05', 'grad_1_05', 'grad_2_1']
labels = [r'Log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu }})$',
          r'Log(R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}})$',
          r'Log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}})$']

# Want to make plots of Re vs Mass
# Then colour code by gradient
# Can do 3x3
# Row = Galaxy
# Column = gradient

# fig, ax = plt.subplots(2, 3, figsize=(17.5, 8))
#
# # Only loop over the columns
# # Row values are set
# for i in range(3):
#     # Extract masses
#     x_value_q = [Mass[k] for k in quiescent_index]
#     x_value_sf = [Mass[l] for l in starforming_index]
#
#     # Extract colour gradients
#     z_value_q = Re_df[f'{gradients[i]}'][quiescent_index]
#     z_value_sf = Re_df[f'{gradients[i]}'][starforming_index]
#
#     z_value_q = np.log10(z_value_q)
#     z_value_sf = np.log10(z_value_sf)
#
#     # Choose one size
#     # In report had 1 micron
#     y_value_q = Re_df['1micron'][quiescent_index]
#     y_value_sf = Re_df['1micron'][starforming_index]
#
#     y_value_q = np.log10(y_value_q)
#     y_value_sf = np.log10(y_value_sf)
#
#     # Smooth over colour gradient
#     smooth_q = lowess(z_value_q, y_value_q, frac=0.6, return_sorted=False)
#     smooth_sf = lowess(z_value_sf, y_value_sf, frac=0.6, return_sorted=False)
#
#     # Make plots
#     # Quiescent [0, 1]
#     sc_q = ax[0, i].scatter(x_value_q, y_value_q, c=smooth_q, cmap='Reds')
#     ax[0, i].grid()
#     ax[0, i].set_box_aspect(1)
#
#     # Only set y-label for first column
#     if i == 0:
#         ax[0, i].set_ylabel(r'Log(R$_{\mathrm{e, 1 \mu m}}$ [kpc])')
#
#     # Remove y-ticks for 2nd and 3rd column only
#     if i != 0:
#         ax[0, i].set_yticklabels([])
#
#     ax[0, i].set_xticklabels([])
#
#     # Make colourbar
#     divider = make_axes_locatable(ax[0, i])
#     cax_q = divider.append_axes("right", size="5%", pad=-0.1)
#     cb_q = fig.colorbar(sc_q, cax=cax_q, orientation='vertical')
#     cb_q.set_label(labels[i])
#
#     # Star-forming [i,1]
#     sc_sf = ax[1, i].scatter(x_value_sf, y_value_sf, c=smooth_sf, cmap='Blues')
#     ax[1, i].grid()
#     ax[1, i].set_box_aspect(1)
#     ax[1, i].set_xlabel(r'Log(M$_\star$/M$_{\odot}$)')
#
#     # Only set y-label for first column
#     if i == 0:
#         ax[1, i].set_ylabel(r'Log(R$_{\mathrm{e, 1 \mu m}}$ [kpc])')
#
#     # Remove y-ticks for 2nd and 3rd column only
#     if i != 0:
#         ax[1, i].set_yticklabels([])
#
#     # Make colourbar
#     divider = make_axes_locatable(ax[1, i])
#     cax_sf = divider.append_axes("right", size="5%", pad=-0.1)
#     cb_sf = fig.colorbar(sc_sf, cax=cax_sf, orientation='vertical')
#     cb_sf.set_label(labels[i])
#
#
# plt.tight_layout()
# plt.show()


# Now want colour gradient vs size
fig, ax = plt.subplots(2, 3, figsize=(12, 8))

for i in range(3):
    # Extract Colour gradient
    y_value_q = Re_df[f'{gradients[i]}'][quiescent_index]
    y_value_sf = Re_df[f'{gradients[i]}'][starforming_index]

    y_value_q = np.log10(y_value_q)
    y_value_sf = np.log10(y_value_sf)

    # Extract sizes
    # Choose 1mu size
    x_value_q = Re_df['1micron'][quiescent_index]
    x_value_sf = Re_df['1micron'][starforming_index]

    x_value_q = np.log10(x_value_q)
    x_value_sf = np.log10(x_value_sf)

    # Make plots
    # Quiscent [0, i]
    ax[0, i].scatter(x_value_q, y_value_q, c='red', alpha=0.5)
    ax[0, i].grid()
    ax[0, i].set_box_aspect(1)
    ax[0, i].set_ylabel(labels[i])
    # ax[0, i].set_ylim(ymin=0, ymax=2)

    # Starforming [1, i]
    ax[1, i].scatter(x_value_sf, y_value_sf, c='blue', alpha=0.5)
    ax[1, i].grid()
    ax[1, i].set_box_aspect(1)
    ax[1, i].set_xlabel(r'Log(R$_{\mathrm{e, 1 \mu m}}$ [kpc])')
    ax[1, i].set_ylabel(labels[i])
    # ax[1, i].set_ylim(ymin=0, ymax=2)

plt.tight_layout()
plt.show()

# Now want colour gradient vs mass
fig, ax = plt.subplots(2, 3, figsize=(12, 8))

for i in range(3):
    # Extract Colour gradient
    y_value_q = Re_df[f'{gradients[i]}'][quiescent_index]
    y_value_sf = Re_df[f'{gradients[i]}'][starforming_index]

    y_value_q = np.log10(y_value_q)
    y_value_sf = np.log10(y_value_sf)

    # Extract mass
    x_value_q = [Mass[k] for k in quiescent_index]
    x_value_sf = [Mass[l] for l in starforming_index]

    # Make plots
    # Quiescent [0, i]
    ax[0, i].scatter(x_value_q, y_value_q, c='red', alpha=0.5)
    ax[0, i].grid()
    ax[0, i].set_box_aspect(1)
    ax[0, i].set_ylabel(labels[i])
    # ax[0, i].set_ylim(ymin=0, ymax=2)

    # Starforming [1, i]
    ax[1, i].scatter(x_value_sf, y_value_sf, c='blue', alpha=0.5)
    ax[1, i].grid()
    ax[1, i].set_box_aspect(1)
    ax[1, i].set_xlabel(r'Log(M$_\star$/M$_{\odot}$)')
    ax[1, i].set_ylabel(labels[i])
    # ax[1, i].set_ylim(ymin=0, ymax=2)

plt.tight_layout()
plt.show()

# Now want colour gradient vs age
fig, ax = plt.subplots(2, 3, figsize=(12, 8))

for i in range(3):
    # Extract Colour gradient
    y_value_q = Re_df[f'{gradients[i]}'][quiescent_index]
    y_value_sf = Re_df[f'{gradients[i]}'][starforming_index]

    y_value_q = np.log10(y_value_q)
    y_value_sf = np.log10(y_value_sf)

    # Extract mass
    x_value_q = [Age[k] for k in quiescent_index]
    x_value_sf = [Age[l] for l in starforming_index]

    # Make plots
    # Quiescent [0, i]
    ax[0, i].scatter(x_value_q, y_value_q, c='red', alpha=0.5)
    ax[0, i].grid()
    ax[0, i].set_box_aspect(1)
    ax[0, i].set_ylabel(labels[i])
    # ax[0, i].set_ylim(ymin=0, ymax=2)

    # Starforming [1, i]
    ax[1, i].scatter(x_value_sf, y_value_sf, c='blue', alpha=0.5)
    ax[1, i].grid()
    ax[1, i].set_box_aspect(1)
    ax[1, i].set_xlabel(r'Age [Gyr]')
    ax[1, i].set_ylabel(labels[i])
    # ax[1, i].set_ylim(ymin=0, ymax=2)

plt.tight_layout()
plt.show()
