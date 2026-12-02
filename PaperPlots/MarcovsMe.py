import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from astropy.cosmology import FlatLambdaCDM
from statsmodels.nonparametric.smoothers_lowess import lowess
from mpl_toolkits.axes_grid1 import make_axes_locatable

plt.rcParams.update({
    'axes.titlesize': 20,       # Title of the axes
    'axes.labelsize': 20,       # X and Y axis labels
    'xtick.labelsize': 18,      # X-axis tick labels
    'ytick.labelsize': 18,      # Y-axis tick labels
    'legend.fontsize': 14,      # Legend font size
    'figure.titlesize': 20      # Figure-wide title (e.g., plt.suptitle)
})


# Set up cosmology
cosmos = FlatLambdaCDM(H0=70, Om0=0.3)

# Set up wavelengths
wavelengths = [2.77, 4.44]

# Open Files

Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')
Marco_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\LEGAC_CEERS_overlap.dat',
    delimiter='\t')

uvj_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\uvj_EAZY.dat',
    delimiter='\t')

# Check overlap
ID_me = Re_df['ID'].values
ID_marco = Marco_df['LEGA-C ID'].values
ID_uvj = uvj_df['id'].values
ID_overlap = [ID_me[i] for i in range(len(ID_me)) if ID_me[i] in ID_marco]

# Convert marco arcsec to kpc
z_overlap_sf, z_overlap_q = [], []
Re_marco_277_q, Re_marco_277_sf, Re_marco_444_q, Re_marco_444_sf = [], [], [], []
Re_me_277_q, Re_me_277_sf, Re_me_444_q, Re_me_444_sf = [], [], [], []

# Interpolate on 0.5, 1, and 2 micron. Marco can only do 2 micron
Re_15_me_sf, Re_15_me_q, Re_2_me_sf, Re_2_me_q = [], [], [], []
Re_15_marco_sf, Re_15_marco_q, Re_2_marco_sf, Re_2_marco_q = [], [], [], []

# UVJ colours
UV_me_sf, UV_me_q, VJ_me_sf, VJ_me_q = [], [], [], []
UV_marco_sf, UV_marco_q, VJ_marco_sf, VJ_marco_q = [], [], [], []

# Gradients
Grad_2_15_me_sf, Grad_2_15_me_q, Grad_2_15_marco_sf, Grad_2_15_marco_q = [], [], [], []

for id in ID_overlap:
    # Find overlapping galaxy index
    index = np.where(ID_marco == id)[0][0]
    index2 = np.where(ID_me == id)[0][0]
    index3 = np.where(ID_uvj == id)[0]

    if len(index3) == 0:
        continue
    index3 = index3[0]

    # Extract galaxy paramters
    re_277 = Marco_df['Re_277 [arcsecs]'][index]
    re_444 = Marco_df['Re_444 [arcsecs]'][index]
    z = Marco_df['z'][index]
    type = Re_df['type'][index2]

    if z == -99.0:
        continue

    # Calculate angular diameter distance
    d_A = cosmos.angular_diameter_distance(z).value
    d_A *= 10 ** 3

    # Convert to kpc
    re_277 *= (np.pi / 180) * (1 / 3600) * d_A
    re_444 *= (np.pi / 180) * (1 / 3600) * d_A

    # Interpolate on 2 micron
    results = np.interp([1.5, 2], [2.77 / (1 + z), 4.44 / (1 + z)], [re_277, re_444])
    result = np.interp(1.5, [2.77 / (1 + z), 4.44 / (1 + z)], [Re_df['F277W'][index2], Re_df['F444W'][index2]])

    # Calculate Re,2/ Re,1.5 gradient
    grad_marco = results[1] / results[0]
    grad_me = Re_df['2micron'][index2] / result

    if type == 'starforming':
        Re_marco_277_sf.append(re_277)
        Re_marco_444_sf.append(re_444)

        Re_15_marco_sf.append(results[0])
        Re_2_marco_sf.append(results[1])

        Re_me_277_sf.append(Re_df['F277W'][index2])
        Re_me_444_sf.append(Re_df['F444W'][index2])

        Re_15_me_sf.append(result)
        Re_2_me_sf.append(Re_df['2micron'][index2])

        z_overlap_sf.append(z)

        UV_me_sf.append(uvj_df['UmV'][index3])
        VJ_me_sf.append(uvj_df['VmJ'][index3])

        UV_marco_sf.append(uvj_df['UmV'][index3])
        VJ_marco_sf.append(uvj_df['VmJ'][index3])

        Grad_2_15_me_sf.append(grad_me)
        Grad_2_15_marco_sf.append(grad_marco)

    else:
        Re_marco_277_q.append(re_277)
        Re_marco_444_q.append(re_444)

        Re_15_marco_q.append(results[0])
        Re_2_marco_q.append(results[1])

        Re_me_277_q.append(Re_df['F277W'][index2])
        Re_me_444_q.append(Re_df['F444W'][index2])

        Re_15_me_q.append(result)
        Re_2_me_q.append(Re_df['2micron'][index2])

        z_overlap_q.append(z)

        UV_me_q.append(uvj_df['UmV'][index3])
        VJ_me_q.append(uvj_df['VmJ'][index3])

        UV_marco_q.append(uvj_df['UmV'][index3])
        VJ_marco_q.append(uvj_df['VmJ'][index3])

        Grad_2_15_me_q.append(grad_me)
        Grad_2_15_marco_q.append(grad_marco)

# Collect in lists
Re_marco= [np.log10(Re_marco_277_sf), np.log10(Re_marco_444_sf), np.log10(Re_marco_277_q), np.log10(Re_marco_444_q)]
Re_me = [np.log10(Re_me_277_sf), np.log10(Re_me_444_sf), np.log10(Re_me_277_q), np.log10(Re_me_444_q)]

Gradients_marco = [np.log10(Grad_2_15_marco_sf), np.log10(Grad_2_15_marco_q)]
Gradients_me = [np.log10(Grad_2_15_me_sf), np.log10(Grad_2_15_me_q)]
Gradients = [Gradients_marco, Gradients_me]

UVJ_marco = [VJ_marco_sf, UV_marco_sf, VJ_marco_q, UV_marco_q]
UVJ_me = [VJ_me_sf, UV_me_sf, VJ_me_q, UV_me_q]
UVJ = [UVJ_marco, UVJ_me]

# Make Re vs Re plots
# Make rows galaxy type
# Make columns the filters
fig, ax = plt.subplots(2, 2, figsize=(10, 10))

for i in range(2):
    for j in range(2):

        # Set color
        if i == 0:
            color = 'royalblue'

        else:
            color = 'red'

        # Set parameters
        if i == 0 and j == 0:
            x_value = Re_marco[0]
            y_value = Re_me[0]
            ax[i, j].set_title('F277W')
            ax[i, j].set_ylabel(r'Log(R$_{\mathrm{e, This Work}}$ [kpc])')
            ax[i, j].set_xticklabels([])

        elif i == 0 and j == 1:
            x_value = Re_marco[1]
            y_value = Re_me[1]
            ax[i, j].set_title('F444W')
            ax[i, j].set_xticklabels([])
            ax[i, j].set_yticklabels([])

        elif i == 1 and j == 0:
            x_value = Re_marco[2]
            y_value = Re_me[2]
            ax[i, j].set_ylabel(r'Log(R$_{\mathrm{e, This Work}}$ [kpc])')
            ax[i, j].set_xlabel(r'Log(R$_{\mathrm{e, Martorano+24}}$ [kpc])')

        else:
            x_value = Re_marco[3]
            y_value = Re_me[3]
            ax[i, j].set_yticklabels([])
            ax[i, j].set_xlabel(r'Log(R$_{\mathrm{e, Martorano+24}}$ [kpc])')

        # Make plot
        xmin, xmax = -0.5, 1.5
        ymin, ymax = -0.5, 1.5
        ax[i, j].scatter(x_value, y_value, color=color)
        ax[i, j].plot([xmin, xmax], [ymin, ymax], color='black', linestyle='--')
        ax[i, j].grid()
        ax[i, j].set_box_aspect(1)
        ax[i, j].set_xlim(xmin=xmin, xmax=xmax)
        ax[i, j].set_ylim(ymin=ymin, ymax=ymax)

plt.tight_layout()
plt.show()


# Make UVJ diagrams
# Left Marco
# Right me

# UVJ boundaries
x_less = np.array([-0.2, 0.69, 1.5, 1.5])
y_less = np.array([1.3, 1.3, 2.01, 2.5])

# Set titles
titles = ['Martorano+24', 'This Work']

fig, ax = plt.subplots(1, 2, figsize=(10, 7))

for i in range(2):

    # Extract parameters
    uvj = UVJ[i]
    x_sf = uvj[0]
    y_sf = uvj[1]

    x_q = uvj[2]
    y_q = uvj[3]

    # Extract gradient
    grad = Gradients[i]
    z_sf = grad[0]
    z_q = grad[1]

    # Smooth over gradient
    smooth_sf = lowess(z_sf, y_sf, frac=0.6, return_sorted=False)
    smooth_q = lowess(z_q, y_q, frac=0.6, return_sorted=False)

    # Make plots
    sc_sf = ax[i].hexbin(x_sf, y_sf, C=smooth_sf, cmap='Blues', gridsize=40)
    sc_q = ax[i].hexbin(x_q, y_q, C=smooth_q, cmap='Reds', gridsize=20)

    # Add colour bars
    divider = make_axes_locatable(ax[i])
    cax1 = divider.append_axes("bottom", size="5%", pad=0.35)
    cax2 = divider.append_axes("bottom", size="5%", pad=0.35)

    cb1 = fig.colorbar(sc_sf, orientation='horizontal', cax=cax1)
    cb2 = fig.colorbar(sc_q, orientation='horizontal', cax=cax2)

    # Plot boundaries
    ax[i].plot([x_less[0], x_less[1]], [y_less[0], y_less[1]], c='black', linestyle='-')
    ax[i].plot([x_less[1], x_less[2]], [y_less[1], y_less[2]], c='black', linestyle='-')
    ax[i].plot([x_less[2], x_less[3]], [y_less[2], y_less[3]], c='black', linestyle='-')

    # Make labels
    ax[i].set_title(titles[i])
    ax[i].set_xlabel('V - J')

    if i == 0:
        ax[i].set_ylabel('U - V')

    if i == 1:
        ax[i].set_yticklabels([])

    ax[i].grid()
    ax[i].set_xlim(xmin=-0.2, xmax=2.5)
    ax[i].set_ylim(ymin=0.25, ymax=2.5)
    ax[i].set_box_aspect(1)

plt.tight_layout()
plt.show()


