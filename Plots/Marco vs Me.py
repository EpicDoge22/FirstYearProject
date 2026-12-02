import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from astropy.cosmology import FlatLambdaCDM
# import seaborn as sns
# from statsmodels.nonparametric.smoothers_lowess import lowess


plt.rcParams.update({
    'axes.titlesize': 20,       # Title of the axes
    'axes.labelsize': 15,       # X and Y axis labels
    'xtick.labelsize': 12,      # X-axis tick labels
    'ytick.labelsize': 12,      # Y-axis tick labels
    'legend.fontsize': 10,      # Legend font size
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
Marco_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\LEGAC_CEERS_overlap.dat',
                       delimiter='\t')

uvj_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\uvj_EAZY.dat',
                     delimiter='\t')


# Check overlap
ID_me = Re_df['ID'].values
ID_marco = Marco_df['LEGA-C ID'].values
ID_uvj = uvj_df['id'].values
ID_overlap = [ID_me[i] for i in range(len(ID_me)) if ID_me[i] in ID_marco]

# Convert marco arcsec to kpc
z_overlap_sf, z_overlap_q  = [], []

Re_marco_277_q, Re_marco_277_sf, Re_marco_444_q, Re_marco_444_sf  = [], [], [], []

Re_me_814_sf, Re_me_814_q, Re_me_115_q, Re_me_115_sf, Re_me_150_q  = [], [], [], [], []
Re_me_150_sf, Re_me_277_q, Re_me_277_sf, Re_me_444_q, Re_me_444_sf = [], [], [], [], []

# Interpolate on 0.5, 1, and 2 micron. Marco can only do 2 micron
Re_05_me_sf, Re_05_me_q, Re_1_me_sf, Re_1_me_q= [], [], [], []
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

    if len(index3)==0:
        continue
    index3 = index3[0]

    # Extract galaxy paramters
    re_277 = Marco_df['Re_277 [arcsecs]'][index]
    re_444 = Marco_df['Re_444 [arcsecs]'][index]
    z = Marco_df['z'][index]
    type = Re_df['type'][index2]

    if z==-99.0:
        continue

    # Calculate angular diameter distance
    d_A = cosmos.angular_diameter_distance(z).value
    d_A *= 10**3

    # Convert to kpc
    re_277 *= (np.pi/180) * (1/3600) * d_A
    re_444 *= (np.pi/180) * (1/3600) * d_A

    # Interpolate on 2 micron
    results = np.interp([1.5, 2], [2.77/(1+z), 4.44/(1+z)], [re_277, re_444])
    result = np.interp(1.5, [2.77/(1+z), 4.44/(1+z)], [Re_df['F277W'][index2], Re_df['F444W'][index2]])

    # Calculate Re,2/ Re,1.5 gradient
    grad_marco = results[1] / results[0]
    grad_me = Re_df['2micron'][index2] / result

    if type == 'starforming':
        Re_marco_277_sf.append(re_277)
        Re_marco_444_sf.append(re_444)

        Re_15_marco_sf.append(results[0])
        Re_2_marco_sf.append(results[1])

        Re_me_814_sf.append(Re_df['F814W'][index2])
        Re_me_115_sf.append(Re_df['F115W'][index2])
        Re_me_150_sf.append(Re_df['F150W'][index2])
        Re_me_277_sf.append(Re_df['F277W'][index2])
        Re_me_444_sf.append(Re_df['F444W'][index2])

        Re_05_me_sf.append(Re_df['0.5micron'][index2])
        Re_1_me_sf.append(Re_df['1micron'][index2])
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

        Re_me_814_q.append(Re_df['F814W'][index2])
        Re_me_115_q.append(Re_df['F115W'][index2])
        Re_me_150_q.append(Re_df['F150W'][index2])
        Re_me_277_q.append(Re_df['F277W'][index2])
        Re_me_444_q.append(Re_df['F444W'][index2])

        Re_05_me_q.append(Re_df['0.5micron'][index2])
        Re_1_me_q.append(Re_df['1micron'][index2])
        Re_15_me_q.append(result)
        Re_2_me_q.append(Re_df['2micron'][index2])

        z_overlap_q.append(z)

        UV_me_q.append(uvj_df['UmV'][index3])
        VJ_me_q.append(uvj_df['VmJ'][index3])

        UV_marco_q.append(uvj_df['UmV'][index3])
        VJ_marco_q.append(uvj_df['VmJ'][index3])

        Grad_2_15_me_q.append(grad_me)
        Grad_2_15_marco_q.append(grad_marco)


# Plot Filter vs Filter
# plt.figure(figsize=(6,4))
# plt.scatter(Re_marco_277_sf, Re_marco_444_sf, color='Blue', label='Martorano et al. (2024) Starforming', marker='o')
# plt.scatter(Re_marco_277_q, Re_marco_444_q, color='Red', label='Martorano et al. (2024) Quiescent', marker='o')
# plt.scatter(Re_me_277_sf, Re_me_444_sf, color='Blue', label='This Work Starforming', marker='*')
# plt.scatter(Re_me_277_q, Re_me_444_q, color='Red', label='This Work Quiescent', marker='*')
# plt.plot([0,25],[0,25], linestyle='--', color='black')
# plt.xlabel(r'F277W R$_\mathrm{e}$ [kpc]')
# plt.ylabel(r'F444 R$_\mathrm{e}$ [kpc]')
# plt.xlim(0,25)
# plt.ylim(0,25)
# plt.grid()
# plt.legend(loc='lower right')
# plt.tight_layout()
# plt.show()


# Plot me vs Marco
fig, axs = plt.subplots(2,2,figsize=(8,7))
plt.subplot(2,2,1)
plt.scatter(np.log10(Re_me_277_sf), np.log10(Re_marco_277_sf), color='royalblue', label='Star-forming', marker='o')
plt.plot([-0.5, 2],[-0.5,2], linestyle='--', color='black')
# plt.xlabel('This Work [kpc]')
plt.ylabel('log(Martorano+24 [kpc])')
plt.title('F277W')
plt.xlim(-0.5,1.5)
plt.ylim(-0.5,1.5)
plt.grid()
axs[0,0].set_box_aspect(1)
# plt.legend()

plt.subplot(2,2,2)
plt.scatter(np.log10(Re_me_277_q), np.log10(Re_marco_277_q), color='Red', label='Quiescent', marker='o')
plt.plot([-0.5, 2],[-0.5,2], linestyle='--', color='black')
# plt.xlabel('This Work [kpc]')
# plt.ylabel('Martorano et al. (2024) [kpc]')
plt.title('F277W')
plt.xlim(-0.5,1.5)
plt.ylim(-0.5,1.5)
plt.grid()
axs[0,1].set_box_aspect(1)
# plt.legend()

plt.subplot(2,2,3)
plt.scatter(np.log10(Re_me_444_sf), np.log10(Re_marco_444_sf), color='royalblue', label='Star-forming', marker='o')
plt.plot([-0.5, 2],[-0.5,2], linestyle='--', color='black')
plt.xlabel('log(This Work [kpc])')
plt.ylabel('log(Martorano+24 [kpc])')
plt.title('F444W')
plt.xlim(-0.5,1.5)
plt.ylim(-0.5,1.5)
plt.grid()
axs[1,0].set_box_aspect(1)
# plt.legend()

plt.subplot(2,2,4)
plt.scatter(np.log10(Re_me_444_q), np.log10(Re_marco_444_q), color='Red', label='Quiescent', marker='o')
plt.plot([-0.5, 2],[-0.5,2], linestyle='--', color='black')
plt.xlabel('log(This Work [kpc])')
# plt.ylabel('Martorano et al. (2024) [kpc]')
plt.title('F444W')
plt.xlim(-0.5,1.5)
plt.ylim(-0.5,1.5)
plt.grid()
# plt.legend()
axs[1,1].set_box_aspect(1)

plt.tight_layout()
plt.show()

plt.rcParams.update({
    'axes.titlesize': 30,       # Title of the axes
    'axes.labelsize': 33,       # X and Y axis labels
    'xtick.labelsize': 30,      # X-axis tick labels
    'ytick.labelsize': 30,      # Y-axis tick labels
    'legend.fontsize': 14,      # Legend font size
    'figure.titlesize': 38      # Figure-wide title (e.g., plt.suptitle)
})

# Bring to rest-frame
lambda_rf_814_sf = [0.814/(1+z) for z in z_overlap_sf]
lambda_rf_115_sf = [1.15/(1+z) for z in z_overlap_sf]
lambda_rf_150_sf = [1.50/(1+z) for z in z_overlap_sf]
lambda_rf_277_sf = [2.77/(1+z) for z in z_overlap_sf]
lambda_rf_444_sf = [4.44/(1+z) for z in z_overlap_sf]

lambda_rf_814_q = [0.814/(1+z) for z in z_overlap_q]
lambda_rf_115_q = [1.15/(1+z) for z in z_overlap_q]
lambda_rf_150_q = [1.50/(1+z) for z in z_overlap_q]
lambda_rf_277_q = [2.77/(1+z) for z in z_overlap_q]
lambda_rf_444_q = [4.44/(1+z) for z in z_overlap_q]

# Plot rest frame wavelengths
fig, axs = plt.subplots(2,2,figsize=(14,16))
plt.subplot(2,2,1)
plt.scatter(np.log10(lambda_rf_814_sf), np.log10(Re_me_814_sf), color='royalblue', label='F814W', marker='^', s=14)
plt.scatter(np.log10(lambda_rf_115_sf), np.log10(Re_me_115_sf), color='royalblue', label='F115W', marker='+', s=14)
plt.scatter(np.log10(lambda_rf_150_sf), np.log10(Re_me_150_sf), color='royalblue', label='F150W', marker='D', s=14)
plt.scatter(np.log10(lambda_rf_277_sf), np.log10(Re_marco_277_sf), color='royalblue', marker='o', label='F277W', s=14)
plt.scatter(np.log10(lambda_rf_444_sf), np.log10(Re_marco_444_sf), color='royalblue', marker='*', label='F444W', s=14)
# plt.xlabel(r'$\lambda_{\mathrm{rest}}$ [$\mathrm{\mu}$m]')
plt.ylabel(r'log(R$_\mathrm{e}$ [kpc])')
plt.title('Star-forming (Martorano+24)')
# plt.xscale('log')
# plt.yscale('log')
plt.legend(ncol=3, loc='lower left', markerscale=4)
plt.grid()
axs[0,0].set_box_aspect(1)

plt.subplot(2,2,2)
plt.scatter(np.log10(lambda_rf_814_sf), np.log10(Re_me_814_sf), color='royalblue', label='F814W', marker='^', s=14)
plt.scatter(np.log10(lambda_rf_115_sf), np.log10(Re_me_115_sf), color='royalblue', label='F115W', marker='+', s=14)
plt.scatter(np.log10(lambda_rf_150_sf), np.log10(Re_me_150_sf), color='royalblue', label='F150W', marker='D', s=14)
plt.scatter(np.log10(lambda_rf_277_sf), np.log10(Re_me_277_sf), color='royalblue', marker='o', label='F277W', s=14)
plt.scatter(np.log10(lambda_rf_444_sf), np.log10(Re_me_444_sf), color='royalblue', marker='*', label='F444W', s=14)
# plt.xlabel(r'$\lambda_{\mathrm{rest}}$ [$\mathrm{\mu}$m]')
# plt.ylabel(r'R$_\mathrm{e}$ [kpc]')
plt.title('Star-forming (This Work)')
# plt.xscale('log')
# plt.yscale('log')
plt.legend(ncol=3, loc='lower left', markerscale=4)
plt.grid()
axs[0,1].set_box_aspect(1)

# fig, axs = plt.subplots(1,2,figsize=(14,10))
plt.subplot(2,2,3)
plt.scatter(np.log10(lambda_rf_814_q), np.log10(Re_me_814_q), color='Red', label='F814W', marker='^', s=14)
plt.scatter(np.log10(lambda_rf_115_q), np.log10(Re_me_115_q), color='Red', label='F115W', marker='+', s=14)
plt.scatter(np.log10(lambda_rf_150_q), np.log10(Re_me_150_q), color='Red', label='F150W', marker='D', s=14)
plt.scatter(np.log10(lambda_rf_277_q), np.log10(Re_marco_277_q), color='Red', marker='o', label='F277W', s=14)
plt.scatter(np.log10(lambda_rf_444_q), np.log10(Re_marco_444_q), color='Red', marker='*', label='F444W', s=14)
plt.xlabel(r'log($\lambda_{\mathrm{rest}}$ [$\mathrm{\mu}$m])')
plt.ylabel(r'log(R$_\mathrm{e}$ [kpc])')
plt.title('Quiescent (Martorano+24)')
# plt.xscale('log')
# plt.yscale('log')
plt.legend(ncol=3, loc='lower left', markerscale=4)
plt.grid()
axs[1,0].set_box_aspect(1)

plt.subplot(2,2,4)
plt.scatter(np.log10(lambda_rf_814_q), np.log10(Re_me_814_q), color='Red', label='F814W', marker='^', s=14)
plt.scatter(np.log10(lambda_rf_115_q), np.log10(Re_me_115_q), color='Red', label='F115W', marker='+', s=14)
plt.scatter(np.log10(lambda_rf_150_q), np.log10(Re_me_150_q), color='Red', label='F150W', marker='D', s=14)
plt.scatter(np.log10(lambda_rf_277_q), np.log10(Re_me_277_q), color='Red', marker='o', label='F277W', s=14)
plt.scatter(np.log10(lambda_rf_444_q), np.log10(Re_me_444_q), color='Red', marker='*', label='F444W', s=14)
plt.xlabel(r'log($\lambda_{\mathrm{rest}}$ [$\mathrm{\mu}$m])')
# plt.ylabel(r'R$_\mathrm{e}$ [kpc]')
plt.title('Quiescent (This Work)')
# plt.xscale('log')
# plt.yscale('log')
plt.legend(ncol=3, loc='lower left', markerscale=4)
plt.grid()
axs[1,1].set_box_aspect(1)

plt.tight_layout()
plt.show()


# Violin Plot for the interpolated values
df_me_sf = pd.DataFrame({
    'l_0.5_sf': 0.5*np.ones(len(Re_05_me_sf)),
    'l_1_sf': np.ones(len(Re_1_me_sf)),
    'l_1.5_sf': 1.5*np.ones(len(Re_15_me_sf)),
    'l_2_sf': 2*np.ones(len(Re_2_me_sf)),
    'Re_0.5_sf': np.log10(Re_05_me_sf),
    'Re_1_sf': np.log10(Re_1_me_sf),
    'Re_1.5_sf': np.log10(Re_15_me_sf),
    'Re_2_sf': np.log10(Re_2_me_sf)
})

df_me_q = pd.DataFrame({
    'l_0.5_q': 0.5*np.ones(len(Re_05_me_q)),
    'l_1_q': np.ones(len(Re_1_me_q)),
    'l_1.5_q': 1.5*np.ones(len(Re_15_me_q)),
    'l_2_q': 2*np.ones(len(Re_2_me_q)),
    'Re_0.5_q': np.log10(Re_05_me_q),
    'Re_1_q': np.log10(Re_1_me_q),
    'Re_1.5_q': np.log10(Re_15_me_q),
    'Re_2_q': np.log10(Re_2_me_q)
})

df_marco_sf = pd.DataFrame({
    'l_0.5_sf': 0.5*np.ones(len(Re_05_me_sf)),
    'l_1_sf': np.ones(len(Re_1_me_sf)),
    'l_1.5_sf': 1.5*np.ones(len(Re_15_marco_sf)),
    'l_2_sf': 2*np.ones(len(Re_2_marco_sf)),
    'Re_0.5_sf': np.log10(Re_05_me_sf),
    'Re_1_sf': np.log10(Re_1_me_sf),
    'Re_1.5_sf': np.log10(Re_15_marco_sf),
    'Re_2_sf': np.log10(Re_2_marco_sf)
})

df_marco_q = pd.DataFrame({
    'l_0.5_q': 0.5*np.ones(len(Re_05_me_q)),
    'l_1_q': np.ones(len(Re_1_me_q)),
    'l_1.5_q': 1.5*np.ones(len(Re_15_marco_q)),
    'l_2_q': 2*np.ones(len(Re_2_me_q)),
    'Re_0.5_q': np.log10(Re_05_me_q),
    'Re_1_q': np.log10(Re_1_me_q),
    'Re_1.5_q': np.log10(Re_15_marco_q),
    'Re_2_q': np.log10(Re_2_marco_q)
})

# fig, axs = plt.subplots(2,2,figsize=(14,10))
# plt.subplot(2, 2, 1)
# sns.violinplot(x='l_0.5_sf', y='Re_0.5_sf', data=df_marco_sf, color='royalblue')
# sns.violinplot(x='l_1_sf', y='Re_1_sf', data=df_marco_sf, color='royalblue')
# sns.violinplot(x='l_1.5_sf', y='Re_1.5_sf', data=df_marco_sf, color='royalblue')
# sns.violinplot(x='l_2_sf', y='Re_2_sf', data=df_marco_sf, color='royalblue')
# plt.xlabel('')# plt.xlabel(r'$\lambda_{\mathrm{rest}}$ [$\mathrm{\mu}$m]')
# plt.ylabel(r'log(R$_\mathrm{e}$ [kpc])')
# plt.title('Star-forming (Martorano+24)')
# axs[0,0].set_box_aspect(1)
# plt.grid()
#
# plt.subplot(2, 2, 2)
# sns.violinplot(x='l_0.5_sf', y='Re_0.5_sf', data=df_me_sf, color='royalblue')
# sns.violinplot(x='l_1_sf', y='Re_1_sf', data=df_me_sf, color='royalblue')
# sns.violinplot(x='l_1.5_sf', y='Re_1.5_sf', data=df_me_sf, color='royalblue')
# sns.violinplot(x='l_2_sf', y='Re_2_sf', data=df_me_sf, color='royalblue')
# plt.xlabel('')# plt.xlabel(r'$\lambda_{\mathrm{rest}}$ [$\mathrm{\mu}$m]')
# plt.ylabel('')# plt.ylabel(r'R$_\mathrm{e}$ [kpc]')
# plt.title('Star-forming (This Work)')
# axs[0,1].set_box_aspect(1)
# plt.grid()
#
# plt.subplot(2,2,3)
# sns.violinplot(x='l_0.5_q', y='Re_0.5_q', data=df_marco_q, color='red')
# sns.violinplot(x='l_1_q', y='Re_1_q', data=df_marco_q, color='red')
# sns.violinplot(x='l_1.5_q', y='Re_1.5_q', data=df_marco_q, color='red')
# sns.violinplot(x='l_2_q', y='Re_2_q', data=df_marco_q, color='red')
# plt.xlabel(r'$\lambda_{\mathrm{rest}}$ [$\mathrm{\mu}$m]')
# plt.ylabel(r'log(R$_\mathrm{e}$ [kpc])')
# plt.title('Quiescent (Martorano+24)')
# plt.grid()
# axs[1,0].set_box_aspect(1)
#
# plt.subplot(2,2,4)
# sns.violinplot(x='l_0.5_q', y='Re_0.5_q', data=df_me_q, color='red')
# sns.violinplot(x='l_1_q', y='Re_1_q', data=df_me_q, color='red')
# sns.violinplot(x='l_1.5_q', y='Re_1.5_q', data=df_me_q, color='red')
# sns.violinplot(x='l_2_q', y='Re_2_q', data=df_me_q, color='red')
# plt.xlabel(r'$\lambda_{\mathrm{rest}}$ [$\mathrm{\mu}$m]')
# plt.ylabel('')# plt.ylabel(r'R$_\mathrm{e}$ [kpc]')
# plt.title('Quiescent (This Work)')
# plt.grid()
# plt.tight_layout()
# axs[1,1].set_box_aspect(1)
#
# plt.show()

# import matplotlib.pyplot as plt
# from statsmodels.nonparametric.smoothers_lowess import lowess
# from mpl_toolkits.axes_grid1.inset_locator import inset_axes
# import numpy as np
#
# plt.rcParams.update({
#     'axes.titlesize': 27,       # Title of the axes
#     'axes.labelsize': 22,       # X and Y axis labels
#     'xtick.labelsize': 19,      # X-axis tick labels
#     'ytick.labelsize': 19,      # Y-axis tick labels
#     'legend.fontsize': 15,      # Legend font size
#     'figure.titlesize': 27      # Figure-wide title (e.g., plt.suptitle)
# })
#
# from mpl_toolkits.axes_grid1.inset_locator import inset_axes
# import numpy as np
# import matplotlib.ticker as mticker
#
# # Boundaries
# x = np.array([-0.2, 0.69, 1.5, 1.5])
# y = np.array([1.3, 1.3, 2.01, 2.5])
#
# # Lowess smooth
# smooth_me_sf = lowess(np.log10(Grad_2_15_me_sf), UV_me_sf, frac=0.6, return_sorted=False)
# smooth_me_q = lowess(np.log10(Grad_2_15_me_q), UV_me_q, frac=0.6, return_sorted=False)
# smooth_marco_sf = lowess(np.log10(Grad_2_15_marco_sf), UV_me_sf, frac=0.6, return_sorted=False)
# smooth_marco_q = lowess(np.log10(Grad_2_15_marco_q), UV_me_q, frac=0.6, return_sorted=False)
#
# fig, ax = plt.subplots(1, 2, figsize=(14, 6))
#
# # Left subplot (Martorano+24)
# hsf_marco = ax[0].hexbin(VJ_marco_sf, UV_marco_sf, C=smooth_marco_sf, cmap='Blues', gridsize=40)
# hq_marco = ax[0].hexbin(VJ_marco_q, UV_marco_q, C=smooth_marco_q, cmap='Reds', gridsize=20)
# ax[0].plot(x, y, color='black')
# ax[0].set_xlim(-0.2, 2)
# ax[0].set_ylim(0, 2.5)
# ax[0].set_xlabel('$V-J$')
# ax[0].set_ylabel('$U-V$')
# ax[0].set_title(r'Martorano+24')
# ax[0].grid()
# ax[0].set_box_aspect(1)
#
# # Horizontal colorbars below x-axis for left subplot
# cax1_sf = inset_axes(ax[0], width="100%", height="3%", loc='lower left',
#                      bbox_to_anchor=(0, -0.22, 1, 1), bbox_transform=ax[0].transAxes, borderpad=0)
# cbar1_sf = fig.colorbar(hsf_marco, cax=cax1_sf, orientation='horizontal')
# cbar1_sf.set_ticks(np.linspace(cbar1_sf.vmin, cbar1_sf.vmax, 5))
# # cbar1_sf.set_label('Star-forming')
#
# cax1_q = inset_axes(ax[0], width="100%", height="3%", loc='lower left',
#                     bbox_to_anchor=(0, -0.32, 1, 1), bbox_transform=ax[0].transAxes, borderpad=0)
# cbar1_q = fig.colorbar(hq_marco, cax=cax1_q, orientation='horizontal')
# cbar1_q.set_ticks(np.linspace(cbar1_q.vmin, cbar1_q.vmax, 5))
# # cbar1_q.set_label('Quiescent')
#
# # Right subplot (This Work)
# hsf_me = ax[1].hexbin(VJ_me_sf, UV_me_sf, C=smooth_me_sf, cmap='Blues', gridsize=40)
# hq_me = ax[1].hexbin(VJ_me_q, UV_me_q, C=smooth_me_q, cmap='Reds', gridsize=20)
# ax[1].plot(x, y, color='black')
# ax[1].set_xlim(-0.2, 2)
# ax[1].set_ylim(0, 2.5)
# ax[1].set_xlabel('$V-J$')
# # No y-label on right subplot for cleaner look
# ax[1].set_title(r'This Work')
# ax[1].grid()
# ax[1].set_box_aspect(1)
#
# # Horizontal colorbars below x-axis for right subplot
# cax2_sf = inset_axes(ax[1], width="100%", height="3%", loc='lower left',
#                      bbox_to_anchor=(0, -0.22, 1, 1), bbox_transform=ax[1].transAxes, borderpad=0)
# cbar2_sf = fig.colorbar(hsf_me, cax=cax2_sf, orientation='horizontal')
# cbar2_sf.set_ticks(np.linspace(cbar2_sf.vmin, cbar2_sf.vmax, 5))
# # cbar2_sf.set_label('Star-forming')
#
# cax2_q = inset_axes(ax[1], width="100%", height="3%", loc='lower left',
#                     bbox_to_anchor=(0, -0.32, 1, 1), bbox_transform=ax[1].transAxes, borderpad=0)
# cbar2_q = fig.colorbar(hq_me, cax=cax2_q, orientation='horizontal')
# cbar2_q.set_ticks(np.linspace(cbar2_q.vmin, cbar2_q.vmax, 5))
# # cbar2_q.set_label('Quiescent')
#
# # fig.subplots_adjust(bottom=0.35, wspace=0.3)  # Uncomment if colorbars get clipped
# def set_rounded_ticks(cbar, num_ticks=5, decimals=3):
#     ticks = np.linspace(cbar.vmin, cbar.vmax, num_ticks)
#     cbar.set_ticks(ticks)
#     fmt_str = f'%.{decimals}f'
#     cbar.ax.xaxis.set_major_formatter(mticker.FormatStrFormatter(fmt_str))
#
# # Left subplot (Martorano+24)
# set_rounded_ticks(cbar1_sf)
# set_rounded_ticks(cbar1_q)
#
# # Right subplot (This Work)
# set_rounded_ticks(cbar2_sf)
# set_rounded_ticks(cbar2_q)
#
# plt.tight_layout()
# plt.show()
#
#
# plt.rcParams.update({
#     'axes.titlesize': 27,       # Title of the axes
#     'axes.labelsize': 22,       # X and Y axis labels
#     'xtick.labelsize': 19,      # X-axis tick labels
#     'ytick.labelsize': 19,      # Y-axis tick labels
#     'legend.fontsize': 15,      # Legend font size
#     'figure.titlesize': 27      # Figure-wide title (e.g., plt.suptitle)
# })
#
# # Make UVJ diagram and colour code by Re,2/Re,1.5 gradient
# # Boundaries
# x = np.array([-0.2, 0.69, 1.5, 1.5])
# y = np.array([1.3, 1.3, 2.01, 2.5])
#
# # Lowess smooth
# smooth_me_sf = lowess(np.log10(Grad_2_15_me_sf), UV_me_sf, frac=0.6, return_sorted=False)
# smooth_me_q = lowess(np.log10(Grad_2_15_me_q), UV_me_q, frac=0.6, return_sorted=False)
# smooth_marco_sf = lowess(np.log10(Grad_2_15_marco_sf), UV_me_sf, frac=0.6, return_sorted=False)
# smooth_marco_q = lowess(np.log10(Grad_2_15_marco_q), UV_me_q, frac=0.6, return_sorted=False)
#
# fig, ax = plt.subplots(1,2,figsize=(14,6))
# plt.subplot(1,2,2)
# hsf_me = plt.hexbin(VJ_me_sf, UV_me_sf, C=smooth_me_sf, cmap='Blues', gridsize=40)
# hq_me = plt.hexbin(VJ_me_q, UV_me_q, C=smooth_me_q, cmap='Reds', gridsize=20)
# plt.plot(x, y, color='black')
# cbarsf_me = plt.colorbar(hsf_me, pad=0.1)
# cbarsq_me = plt.colorbar(hq_me, pad=0.1)
# # cbarsf_me.ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('%.2f'))
# # cbarsq_me.ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('%.2f'))
# plt.xlim(-0.2, 2)
# plt.ylim(0,2.5)
# plt.xlabel('$V-J$')
# # plt.ylabel('$U-V$')
# plt.title(r'This Work')# R$_{\mathrm{e, 2 \mu m}}$ / R$_{\mathrm{e, 1.5 \mu m}}$')
# plt.grid()
# ax[0].set_box_aspect(1)
#
# plt.subplot(1,2,1)
# hsf_marco = plt.hexbin(VJ_marco_sf, UV_marco_sf, C=smooth_marco_sf,cmap='Blues', gridsize=40)
# hq_marco = plt.hexbin(VJ_marco_q, UV_marco_q, C=smooth_marco_q, cmap='Reds', gridsize=20)
# plt.plot(x, y, color='black')
# cbarsf_marco = plt.colorbar(hsf_marco, pad=0.1)
# cbarq_marco = plt.colorbar(hq_marco, pad=0.1)
# # cbarsf_marco.ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('%.2f'))
# # cbarq_marco.ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('%.2f'))
# plt.xlim(-0.2, 2)
# plt.ylim(0,2.5)
# plt.xlabel('$V-J$')
# plt.ylabel('$U-V$')
# plt.title(r'Martorano+24')# R$_{\mathrm{e, 2 \mu m}}$ / R$_{\mathrm{e, 1.5 \mu m}}$')
# plt.grid()
# ax[1].set_box_aspect(1)
#
# plt.tight_layout()
# plt.show()