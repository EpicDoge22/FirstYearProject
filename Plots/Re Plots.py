import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess
import seaborn as sns

# plt.rcParams.update({
#     'axes.titlesize': 25,       # Title of the axes
#     'axes.labelsize': 22,       # X and Y axis labels
#     'xtick.labelsize': 17,      # X-axis tick labels
#     'ytick.labelsize': 17,      # Y-axis tick labels
#     'legend.fontsize': 14,      # Legend font size
#     'figure.titlesize': 25      # Figure-wide title (e.g., plt.suptitle)
# })

# Open files
Re_df = pd.read_csv('C:\\Users\\noahk\OneDrive\Documents\Leiden\MSc\First Research Project\FirstYearProject\Science Files\Re Final.dat', delimiter='\t')
legac_team_df = pd.read_csv('C:\\Users\\noahk\OneDrive\Documents\Leiden\MSc\First Research Project\FirstYearProject\Science Files\legac_team.cat', comment='#', sep=r'\s+')

# Parameters for arrays
filters = ['F814W', 'F115W', 'F150W', 'F277W', 'F444W']
inter = ['0.5micron', '1micron', '2micron']
gradients = ['grad_2_1','grad_2_05' ,'grad_1_05']
wavelengths_obs = [0.814, 1.15, 1.498, 2.771, 4.434]
wavelengths_rest = [0.5, 1, 2]

# Extract parameters
Stellar_mass = legac_team_df['MAGPHYS_M_STARS']
z = Re_df['z']
ID_cosmos = Re_df['ID']
ID_legac = legac_team_df['ID']

# Find overlapping stellar mass
Mass = [Stellar_mass[np.where(ID_legac == id)[0][0]] for id in ID_cosmos]

# Set up for quiescent or starforming
quiescent = np.where(Re_df['type'] == 'quiescent')[0]
starforming = np.where(Re_df['type'] == 'starforming')[0]

plt.rcParams.update({
    'axes.titlesize': 20,       # Title of the axes
    'axes.labelsize': 14,       # X and Y axis labels
    'xtick.labelsize': 12,      # X-axis tick labels
    'ytick.labelsize': 12,      # Y-axis tick labels
    'legend.fontsize': 11,      # Legend font size
    'figure.titlesize': 20      # Figure-wide title (e.g., plt.suptitle)
})

## Re vs Re plots ###
fix, axes = plt.subplots(2,4, figsize=(10,7))
flat_axes = axes.flatten()

ax = flat_axes[0]
ax.grid()
ax.plot([-0.5, 2], [-0.5,2], linestyle='--', color='black')
ax.scatter(np.log10(Re_df[filters[0]][starforming]), np.log10(Re_df[filters[1]][starforming]), color='royalblue', alpha=0.5, label='Star-forming')
ax.scatter(np.log10(Re_df[filters[0]][quiescent]), np.log10(Re_df[filters[1]][quiescent]), color='red', alpha=0.5, label='Quiescent')
ax.legend(loc='upper left')
ax.set_xlim(xmin=-0.5,xmax=2)
ax.set_ylim(ymin=-0.5, ymax=2)
ax.set_xlabel(f'log({filters[0]} R$_{{\mathrm{{e}}}}$ [kpc])')
ax.set_ylabel(f'log({filters[1]} R$_{{\mathrm{{e}}}}$ [kpc])')
ax.set_box_aspect(1)

ax1 = flat_axes[1]
ax1.grid()
ax1.scatter(np.log10(Re_df[filters[1]][starforming]), np.log10(Re_df[filters[2]][starforming]), color='royalblue', alpha=0.5, label='Starforming')
ax1.scatter(np.log10(Re_df[filters[1]][quiescent]), np.log10(Re_df[filters[2]][quiescent]), color='red', alpha=0.5, label='Quiescent')
ax1.plot([-0.5, 2], [-0.5,2], linestyle='--', color='black')
# ax1.legend(loc='upper right')
ax1.set_xlim(xmin=-0.5,xmax=1.5)
ax1.set_ylim(ymin=-0.5, ymax=1.5)
ax1.set_xlabel(f'log({filters[1]} R$_{{\mathrm{{e}}}}$ [kpc])')
ax1.set_ylabel(f'log({filters[2]} R$_{{\mathrm{{e}}}}$ [kpc])')
ax1.set_box_aspect(1)

ax2 = flat_axes[2]
ax2.grid()
ax2.scatter(np.log10(Re_df[filters[2]][starforming]), np.log10(Re_df[filters[3]][starforming]), color='royalblue', alpha=0.5, label='Star-forming')
ax2.scatter(np.log10(Re_df[filters[2]][quiescent]), np.log10(Re_df[filters[3]][quiescent]), color='red', alpha=0.5, label='Quiescent')
ax2.plot([-0.5, 2], [-0.5,2], linestyle='--', color='black')
# ax2.legend(loc='upper right')
ax2.set_xlim(xmin=-0.5,xmax=1.5)
ax2.set_ylim(ymin=-0.5, ymax=1.5)
ax2.set_xlabel(f'log({filters[2]} R$_{{\mathrm{{e}}}}$ [kpc])')
ax2.set_ylabel(f'log({filters[3]} R$_{{\mathrm{{e}}}}$ [kpc])')
ax2.set_box_aspect(1)

ax3 = flat_axes[3]
ax3.grid()
ax3.scatter(np.log10(Re_df[filters[3]][starforming]), np.log10(Re_df[filters[4]][starforming]), color='royalblue', alpha=0.5, label='Star-forming')
ax3.scatter(np.log10(Re_df[filters[3]][quiescent]), np.log10(Re_df[filters[4]][quiescent]), color='red', alpha=0.5, label='Quiescent')
ax3.plot([-0.5, 2], [-0.5,2], linestyle='--', color='black')
# ax3.legend(loc='upper right')
ax3.set_xlim(xmin=-0.5,xmax=1.5)
ax3.set_ylim(ymin=-0.5,ymax=1.5)
ax3.set_xlabel(f'log({filters[3]} R$_{{\mathrm{{e}}}}$ [kpc])')
ax3.set_ylabel(f'log({filters[4]} R$_{{\mathrm{{e}}}}$ [kpc])')
ax3.set_box_aspect(1)


plt.tight_layout()
plt.show()

############### Plot Re vs lambda, for both observed and rest. Colour code by Mass ############
# Mass_q = []
# Re_814_q = []
# Re_115_q = []
# Re_150_q = []
# Re_277_q = []
# Re_444_q = []
# lambda_814_rest_q = []
# lambda_115_rest_q = []
# lambda_150_rest_q = []
# lambda_277_rest_q = []
# lambda_444_rest_q = []
# Re_05_q = []
# Re_1_q = []
# Re_2_q = []
#
# Mass_sf = []
# Re_814_sf = []
# Re_115_sf = []
# Re_150_sf = []
# Re_277_sf = []
# Re_444_sf = []
# lambda_814_rest_sf = []
# lambda_115_rest_sf = []
# lambda_150_rest_sf = []
# lambda_277_rest_sf = []
# lambda_444_rest_sf = []
# Re_05_sf = []
# Re_1_sf = []
# Re_2_sf = []
#
# # Sort mass
# for i in range(len(Re_df['ID'])):
#     id = Re_df['ID'][i]
#
#     # Find in legac_team
#     index1 = np.where(ID_legac == id)[0]
#
#     if len(index1) == 0:
#         continue
#
#     # Extract relevant parameters
#     mass = Stellar_mass[index1].values[0]
#     re_814 = Re_df[filters[0]][i]
#     re_115 = Re_df[filters[1]][i]
#     re_150 = Re_df[filters[2]][i]
#     re_277 = Re_df[filters[3]][i]
#     re_444 = Re_df[filters[4]][i]
#     re_05 = Re_df[inter[0]][i]
#     re_1 = Re_df[inter[1]][i]
#     re_2 = Re_df[inter[2]][i]
#     z = Re_df['z'][i]
#     lambda_814_rest = wavelengths_obs[0]/(1+z)
#     lambda_115_rest = wavelengths_obs[1]/(1+z)
#     lambda_150_rest = wavelengths_obs[2]/(1+z)
#     lambda_277_rest = wavelengths_obs[3]/(1+z)
#     lambda_444_rest = wavelengths_obs[4]/(1+z)
#
#     type = Re_df['type'][i]
#
#     # Sort to qui or sf
#     if type=='starforming':
#         Mass_sf.append(mass)
#         Re_814_sf.append(re_814)
#         Re_115_sf.append(re_115)
#         Re_150_sf.append(re_150)
#         Re_277_sf.append(re_277)
#         Re_444_sf.append(re_444)
#         lambda_814_rest_sf.append(lambda_814_rest)
#         lambda_115_rest_sf.append(lambda_115_rest)
#         lambda_150_rest_sf.append(lambda_150_rest)
#         lambda_277_rest_sf.append(lambda_277_rest)
#         lambda_444_rest_sf.append(lambda_444_rest)
#         Re_05_sf.append(re_05)
#         Re_1_sf.append(re_1)
#         Re_2_sf.append(re_2)
#
#     else:
#         Mass_q.append(mass)
#         Re_814_q.append(re_814)
#         Re_115_q.append(re_115)
#         Re_150_q.append(re_150)
#         Re_277_q.append(re_277)
#         Re_444_q.append(re_444)
#         lambda_814_rest_q.append(lambda_814_rest)
#         lambda_115_rest_q.append(lambda_115_rest)
#         lambda_150_rest_q.append(lambda_150_rest)
#         lambda_277_rest_q.append(lambda_277_rest)
#         lambda_444_rest_q.append(lambda_444_rest)
#         Re_05_q.append(re_05)
#         Re_1_q.append(re_1)
#         Re_2_q.append(re_2)
#
# smoothed_q = lowess(np.array(Mass_q), np.array(Re_814_q),frac=0.6, return_sorted=False)
# smoothed_sf = lowess(np.array(Mass_sf), np.array(Re_814_sf), frac=0.6, return_sorted=False)
#
# #### Violin plot for interpolated values
# df_sf = pd.DataFrame({
#     'l_0.5_sf': 0.5*np.ones(len(Re_05_sf)),
#     'l_1_sf': np.ones(len(Re_1_sf)),
#     'l_2_sf': 2*np.ones(len(Re_2_sf)),
#     'Re_0.5_sf': np.log10(Re_05_sf),
#     'Re_1_sf': np.log10(Re_1_sf),
#     'Re_2_sf': np.log10(Re_2_sf)
# })
#
# df_q = pd.DataFrame({
#     'l_0.5_q': 0.5*np.ones(len(Re_05_q)),
#     'l_1_q': np.ones(len(Re_1_q)),
#     'l_2_q': 2*np.ones(len(Re_2_q)),
#     'Re_0.5_q': np.log10(Re_05_q),
#     'Re_1_q': np.log10(Re_1_q),
#     'Re_2_q': np.log10(Re_2_q)
# })
#
# import matplotlib.pyplot as plt
# from mpl_toolkits.axes_grid1.inset_locator import inset_axes
# import numpy as np
#
# plt.rcParams.update({
#     'axes.titlesize': 38,       # Title of the axes
#     'axes.labelsize': 33,       # X and Y axis labels
#     'xtick.labelsize': 30,      # X-axis tick labels
#     'ytick.labelsize': 30,      # Y-axis tick labels
#     'legend.fontsize': 20,      # Legend font size
#     'figure.titlesize': 38      # Figure-wide title (e.g., plt.suptitle)
# })
#
# fig, axs = plt.subplots(2, 2, figsize=(18, 25))
#
# # -----------------------
# # Left panel: Star-forming
# # -----------------------
# sc0 = axs[0,0].scatter(np.log10(lambda_814_rest_sf), np.log10(Re_814_sf),
#                      c=smoothed_sf, cmap='Blues', marker='o', label=filters[0], s=20)
# axs[0,0].scatter(np.log10(lambda_115_rest_sf), np.log10(Re_150_sf),
#                c=smoothed_sf, cmap='Blues', marker='*', label=filters[1], s=20)
# axs[0,0].scatter(np.log10(lambda_150_rest_sf), np.log10(Re_150_sf),
#                c=smoothed_sf, cmap='Blues', marker='v', label=filters[2], s=20)
# axs[0,0].scatter(np.log10(lambda_277_rest_sf), np.log10(Re_277_sf),
#                c=smoothed_sf, cmap='Blues', marker='^', label=filters[3], s=20)
# axs[0,0].scatter(np.log10(lambda_444_rest_sf), np.log10(Re_444_sf),
#                c=smoothed_sf, cmap='Blues', marker='s', label=filters[4], s=20)
#
# axs[0,0].set_title('Star-forming')
# axs[0,0].set_ylabel(r'log(R$_\mathrm{e}$ [kpc])')
# axs[0,0].set_xlabel(r'log($\lambda_{\mathrm{rest}}$ [$\mu$m])')
# axs[0,0].set_ylim(-0.5, 2)
# axs[0,0].set_xlim(-0.5, 0.6)
# axs[0,0].legend(ncol=3, loc='lower left', markerscale=4)
# axs[0,0].grid()
# axs[0,0].set_box_aspect(1)
#
# # Colorbar attached to axs[0] x-axis (width matches plotting region)
# cax0 = inset_axes(axs[0,0], width="100%", height="3%",
#                   loc="lower left",
#                   bbox_to_anchor=(0, -0.20, 1, 1),  # moved down
#                   bbox_transform=axs[0,0].transAxes,
#                   borderpad=0)
# cb0 = fig.colorbar(sc0, cax=cax0, orientation='horizontal')
# cb0.set_label(r'log(M$_*$/M$_{\odot}$)')
#
# # -----------------------
# # Right panel: Quiescent
# # -----------------------
# sc1 = axs[0, 1].scatter(np.log10(lambda_814_rest_q), np.log10(Re_814_q),
#                      c=smoothed_q, cmap='Reds', marker='o', label=filters[0], s=20)
# axs[0, 1].scatter(np.log10(lambda_115_rest_q), np.log10(Re_150_q),
#                c=smoothed_q, cmap='Reds', marker='*', label=filters[1], s=20)
# axs[0, 1].scatter(np.log10(lambda_150_rest_q), np.log10(Re_150_q),
#                c=smoothed_q, cmap='Reds', marker='v', label=filters[2], s=20)
# axs[0, 1].scatter(np.log10(lambda_277_rest_q), np.log10(Re_277_q),
#                c=smoothed_q, cmap='Reds', marker='^', label=filters[3], s=20)
# axs[0, 1].scatter(np.log10(lambda_444_rest_q), np.log10(Re_444_q),
#                c=smoothed_q, cmap='Reds', marker='8', label=filters[4], s=20)
#
# axs[0, 1].set_title('Quiescent')
# axs[0, 1].set_xlabel(r'log($\lambda_{\mathrm{rest}}$ [$\mu$m])')
# axs[0, 1].set_ylim(-0.5, 1.5)
# axs[0, 1].set_xlim(-0.5, 0.6)
# axs[0, 1].legend(ncol=3, loc='lower left', markerscale=4)
# axs[0, 1].grid()
# axs[0, 1].set_box_aspect(1)
#
# # Colorbar attached to axs[1] x-axis
# cax1 = inset_axes(axs[0, 1], width="100%", height="3%",
#                   loc="lower left",
#                   bbox_to_anchor=(0, -0.20, 1, 1),
#                   bbox_transform=axs[0, 1].transAxes,
#                   borderpad=0)
# cb1 = fig.colorbar(sc1, cax=cax1, orientation='horizontal')
# cb1.set_label(r'log(M$_*$/M$_{\odot}$)')
#
# # #### Violin Plots ###
# # plt.rcParams.update({
# #     'axes.titlesize': 20,       # Title of the axes
# #     'axes.labelsize': 15,       # X and Y axis labels
# #     'xtick.labelsize': 12,      # X-axis tick labels
# #     'ytick.labelsize': 12,      # Y-axis tick labels
# #     'legend.fontsize': 10,      # Legend font size
# #     'figure.titlesize': 20      # Figure-wide title (e.g., plt.suptitle)
# # })
# #
# # fig, axes = plt.subplots(1,2,figsize=(8,4))
# plt.subplot(2, 2, 3)
# sns.violinplot(x='l_0.5_sf', y='Re_0.5_sf', data=df_sf, color='royalblue')
# sns.violinplot(x='l_1_sf', y='Re_1_sf', data=df_sf, color='royalblue')
# sns.violinplot(x='l_2_sf', y='Re_2_sf', data=df_sf, color='royalblue')
# plt.ylim(ymin=-0.5, ymax=1.5)
# # plt.xlabel('')
# # plt.ylabel('')
# plt.xlabel(r'$\lambda_{\mathrm{rest}}$ [$\mu$m]')
# plt.ylabel(r'log(R$_\mathrm{e}$ [kpc])')
# # plt.title('Star-forming')
# axs[1, 0].set_box_aspect(1)
# plt.grid()
#
# plt.subplot(2,2,4)
# sns.violinplot(x='l_0.5_q', y='Re_0.5_q', data=df_q, color='red')
# sns.violinplot(x='l_1_q', y='Re_1_q', data=df_q, color='red')
# sns.violinplot(x='l_2_q', y='Re_2_q', data=df_q, color='red')
# plt.ylim(ymin=-0.5, ymax=1.5)
# plt.ylabel('')
# plt.xlabel(r'$\lambda_{\mathrm{rest}}$ [$\mu$m]')
# # plt.ylabel(r'R$_\mathrm{e}$ [kpc]')
# # plt.title('Quiescent')
# plt.grid()
# axs[1, 1].set_box_aspect(1)
#
# plt.tight_layout()
# plt.show()


# # Prepare figure and axes once
# fig, (ax_sf, ax_q) = plt.subplots(1, 2, figsize=(10, 5))
# ax_sf.set_title('Starforming')
# ax_q.set_title('Quiescent')
#
# # Set common axis labels and grid
# for ax in (ax_sf, ax_q):
#     ax.set_xlabel(r'$\lambda_{obs}$ [$\mu$m]')
#     ax.set_ylabel(r'R$_e$ [kpc]')
#     ax.set_yscale('log')
#     ax.set_xscale('log')
#     ax.grid(True, which='both', linestyle='--', linewidth=0.5)
#
# # Loop once and plot accordingly
# for _, row in Re_df.iterrows():
#     res = [row[filters[0]], row[filters[2]], row[filters[2]], row[filters[3]], row[filters[4]]]
#     if row['type'] == 'starforming':
#         ax_sf.plot(wavelengths, res, color='blue', alpha=0.2)
#         ax_sf.scatter(wavelengths, res, color='blue', alpha=0.2, s=10)
#     else:
#         ax_q.plot(wavelengths, res, color='red', alpha=0.2)
#         ax_q.scatter(wavelengths, res, color='red', alpha=0.2, s=10)
#
# plt.tight_layout()
# plt.show()


