import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess

# Load data
Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')
uvj_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\uvj_EAZY.dat',
    delimiter='\t')

# Merge on galaxy ID
merged = pd.merge(Re_df, uvj_df, left_on='ID', right_on='id', how='inner')

# Split by type
sf = merged[merged['type'] == 'starforming']
q = merged[merged['type'] != 'starforming']  # catches 'quiescent' or anything else

# Gradients to process
gradients = {
    r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu }}$': 'grad_2_05',
    r'R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$': 'grad_1_05',
    r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$': 'grad_2_1'
}

# UVJ boundary polygon
x_less = np.array([-0.2, 0.69, 1.5, 1.5])
y_less = np.array([1.3, 1.3, 2.01, 2.5])

fig, axes = plt.subplots(1, 3, figsize=(12, 5), sharey=True)

# Smooth gradients
smooth_sf = lowess(np.log10(sf['grad_2_05']), sf['UmV'], frac=0.6, return_sorted=False)
smooth_q = lowess(np.log10(q['grad_2_05']), q['UmV'], frac=0.6, return_sorted=False)
# Plot hexbin
hsf = axes[0].hexbin(sf['VmJ'], sf['UmV'], C=smooth_sf, cmap='Blues', gridsize=40)
hq = axes[0].hexbin(q['VmJ'], q['UmV'], C=smooth_q, cmap='Reds', gridsize=20)
# UVJ boundary
axes[0].plot(x_less, y_less, color='black')
axes[0].set_xlabel(r'$V - J$')
axes[0].set_title(r'log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu}}$)')
axes[0].grid(True)
axes[0].set_xlim(xmin=-0.2)
axes[0].set_ylim(ymax=2.5)
axes[0].set_box_aspect(1)
axes[0].set_ylabel(r'$U - V$')
# Add colorbars
cbarq = fig.colorbar(hq, ax=axes[0], orientation='horizontal', pad=0.05)
cbarsf = fig.colorbar(hsf, ax=axes[0], orientation='horizontal', pad=0.05)

smooth_sf = lowess(np.log10(sf['grad_1_05']), sf['UmV'], frac=0.6, return_sorted=False)
smooth_q = lowess(np.log10(q['grad_1_05']), q['UmV'], frac=0.6, return_sorted=False)
# Plot hexbin
hsf = axes[1].hexbin(sf['VmJ'], sf['UmV'], C=smooth_sf, cmap='Blues', gridsize=40)
hq = axes[1].hexbin(q['VmJ'], q['UmV'], C=smooth_q, cmap='Reds', gridsize=20)
# UVJ boundary
axes[1].plot(x_less, y_less, color='black')
axes[1].set_xlabel(r'$V - J$')
axes[1].set_title(r'log(R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu}}$)')
axes[1].grid(True)
axes[1].set_xlim(xmin=-0.2)
axes[1].set_ylim(ymax=2.5)
axes[1].set_box_aspect(1)
axes[1].set_ylabel(r'$U - V$')
# Add colorbars
cbarq = fig.colorbar(hq, ax=axes[1], orientation='horizontal', pad=0.05)
cbarsf = fig.colorbar(hsf, ax=axes[1], orientation='horizontal', pad=0.05)

smooth_sf = lowess(np.log10(sf['grad_2_1']), sf['UmV'], frac=0.6, return_sorted=False)
smooth_q = lowess(np.log10(q['grad_2_1']), q['UmV'], frac=0.6, return_sorted=False)
# Plot hexbin
hsf = axes[2].hexbin(sf['VmJ'], sf['UmV'], C=smooth_sf, cmap='Blues', gridsize=40)
hq = axes[2].hexbin(q['VmJ'], q['UmV'], C=smooth_q, cmap='Reds', gridsize=20)
# UVJ boundary
axes[2].plot(x_less, y_less, color='black')
axes[2].set_xlabel(r'$V - J$')
axes[2].set_title(r'log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu}}$)')
axes[2].grid(True)
axes[2].set_xlim(xmin=-0.2)
axes[2].set_ylim(ymax=2.5)
axes[2].set_box_aspect(1)
axes[2].set_ylabel(r'$U - V$')
# Add colorbars
cbarq = fig.colorbar(hq, ax=axes[2], orientation='horizontal', pad=0.05)
cbarsf = fig.colorbar(hsf, ax=axes[2], orientation='horizontal', pad=0.05)

# cbarq.ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('%.2f'))
# cbarsf.ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('%.2f'))

plt.tight_layout()
plt.show()

import matplotlib.pyplot as plt

plt.rcParams.update({
    'axes.titlesize': 27,  # Title of the axes
    'axes.labelsize': 22,  # X and Y axis labels
    'xtick.labelsize': 19,  # X-axis tick labels
    'ytick.labelsize': 19,  # Y-axis tick labels
    'legend.fontsize': 15,  # Legend font size
    'figure.titlesize': 27  # Figure-wide title (e.g., plt.suptitle)
})

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

# from statsmodels.nonparametric.smoothers_lowess import lowess  # assuming already imported

fig, ax = plt.subplots(1, 3, figsize=(12, 5), sharey=True)

for i, grad_name, grad_col in zip(, gradients.items()):
    # Lowess smoothing (x: UmV; y: log10(gradient))
    smooth_sf = lowess(np.log10(sf[grad_col]), sf['UmV'], frac=0.6, return_sorted=False)
    smooth_q = lowess(np.log10(q[grad_col]), q['UmV'], frac=0.6, return_sorted=False)

    # New figure/axes for this gradient
    # fig, ax = plt.subplots(figsize=(6, 7.5))

    # Hexbin plots (C=color values from LOWESS; positions from UVJ plane)
    hsf = ax[i].hexbin(sf['VmJ'], sf['UmV'], C=smooth_sf, cmap='Blues', gridsize=40)
    hq = ax[i].hexbin(q['VmJ'], q['UmV'], C=smooth_q, cmap='Reds', gridsize=20)

    # UVJ boundary
    ax[i].plot(x_less, y_less, color='black', linewidth=1)

    # Labels, limits, style
    ax[i].set_xlabel(r'$V - J$')
    ax[i].set_ylabel(r'$U - V$')
    ax[i].set_title(f'log({grad_name})')
    ax[i].grid(True)
    ax[i].set_xlim(left=-0.2)
    ax[i].set_ylim(top=2.5)
    ax[i].set_box_aspect(1)

    # Leave room at the bottom for two horizontal colorbars
    fig.subplots_adjust(bottom=0.30)

    # -------- Horizontal colorbars attached to x-axis --------
    # Bottom bar for hsf (Blues)
    cax_bottom1 = inset_axes(ax[i], width="100%", height="3%",
                             loc="lower left",
                             bbox_to_anchor=(0, -0.18, 1, 1),  # adjust y to move the bar
                             bbox_transform=ax[i].transAxes,
                             borderpad=0)
    cb1 = fig.colorbar(hsf, cax=cax_bottom1, orientation='horizontal')
    # cb1.set_label('Star-forming')

    # Second bar below the first for hq (Reds)
    cax_bottom2 = inset_axes(ax[i], width="100%", height="3%",
                             loc="lower left",
                             bbox_to_anchor=(0, -0.30, 1, 1),
                             bbox_transform=ax[i].transAxes,
                             borderpad=0)
    cb2 = fig.colorbar(hq, cax=cax_bottom2, orientation='horizontal')
    # cb2.set_label('Quiescent')

plt.tight_layout()
plt.show()

# for i in zip(gradients.items()):
#     smooth_sf = lowess(np.log10(sf[i[0][1]]), sf['UmV'], frac=0.6, return_sorted=False)
#     smooth_q = lowess(np.log10(q[i[0][1]]), q['UmV'], frac=0.6, return_sorted=False)
#
#     # Plot hexbin
#     hsf = plt.hexbin(sf['VmJ'], sf['UmV'], C=smooth_sf, cmap='Blues', gridsize=40)
#     hq = plt.hexbin(q['VmJ'], q['UmV'], C=smooth_q, cmap='Reds', gridsize=20)
#
#     # UVJ boundary
#     plt.plot(x_less, y_less, color='black')
#     plt.xlabel(r'$V - J$')
#     plt.title(f'log({i[0][0]})')
#     plt.grid(True)
#     plt.xlim(xmin=-0.2)
#     plt.ylim(ymax=2.5)
#
#     # Add colorbars
#     plt.colorbar(hq,  orientation='vertical', pad=0.05)
#     plt.colorbar(hsf, orientation='vertical', pad=0.05)
#
#     plt.ylabel(r'$U - V$')
#     plt.tight_layout()
#     plt.show()
