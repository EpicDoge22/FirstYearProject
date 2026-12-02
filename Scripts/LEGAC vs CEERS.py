import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from astropy.cosmology import FlatLambdaCDM
from statsmodels.nonparametric.smoothers_lowess import lowess

# Create cosmology
cosmo = FlatLambdaCDM(H0=70, Om0=0.3)

# Open files
ceers = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/LEGAC_CEERS_overlap.dat', delimiter='\t')
legac = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re_Ceers.dat', delimiter='\t')
Re = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', delimiter='\t')
uvj_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/uvj_EAZY.dat', delimiter='\t')


z = ceers['z']
ceers_277 = ceers['Re_277 [arcsecs]']
ceers_444 = ceers['Re_444 [arcsecs]']

rf_277 = []
rf_444 = []
kpc_277 = []
kpc_444 = []
interp1 = []
interp2 = []
grad_15_over_1 = []
grad_15_over_05 = []
grad_2_over_1 = []
grad_2_over_05 = []
UV = []
VJ = []

for i in range(len(z)):

    if z[i]==-99.0:
        continue

    id_ceers = ceers['LEGA-C ID'][i]
    index = np.where(Re['ID']==id_ceers)[0]
    index2 = np.where(uvj_df['id']==id_ceers)[0]

    if len(index) == 0 or len(index2) == 0:
        continue

    type = Re['type'][index[0]]

    if type!='quiescent':
        continue

    UmV = uvj_df['UmV'][index2[0]]
    VmJ = uvj_df['VmJ'][index2[0]]

    lambda_rf1 = 2.77 / (1 + z[i])
    lambda_rf2 = 4.44 / (1 + z[i])

    # Convert from arcsec to kpc
    dA = cosmo.angular_diameter_distance(z[i]).value
    dA *= 10**3

    re_277_ceers = ceers_277[i] * (np.pi/180) * (1/3600) * dA
    re_444_ceers = ceers_444[i] * (np.pi/180) * (1/3600) * dA

    results = np.interp([1.5, 2], [lambda_rf1, lambda_rf2], [re_277_ceers, re_444_ceers])

    re_05 = Re['0.5micron'][index].values[0]
    re_1 = Re['1micron'][index].values[0]

    re_15_over_1 = results[0] / re_1
    re_15_over_05 = results[0] / re_05
    re_2_over_1 = results[1] / re_1
    re_2_over_05 = results[1] / re_05

    rf_277.append(lambda_rf1)
    rf_444.append(lambda_rf2)
    kpc_277.append(re_277_ceers)
    kpc_444.append(re_444_ceers)
    interp1.append(results[0])
    interp2.append(results[1])
    grad_15_over_1.append(re_15_over_1)
    grad_15_over_05.append(re_15_over_1)
    grad_2_over_1.append(re_2_over_1)
    grad_2_over_05.append(re_2_over_05)
    UV.append(UmV)
    VJ.append(VmJ)

# LOESS smoothing
smooth_15_over_1 = lowess( np.array(grad_15_over_1),np.array(VJ), frac=0.6, return_sorted=False)
smooth_15_over_05 = lowess( np.array(grad_15_over_05), np.array(VJ),frac=0.6, return_sorted=False)
smooth_2_over_1 = lowess( np.array(grad_2_over_1),np.array(VJ),frac=0.6, return_sorted=False)
smooth_2_over_05 = lowess(np.array(grad_2_over_05), np.array(VJ),frac=0.6, return_sorted=False)

# Limits for UVJ
x_less, y_less = np.array([0, 0.69, 1.5, 1.5]), np.array([1.3, 1.3, 2.01, 2.5])

plt.subplot(2,2,1)
hsf1 = plt.hexbin(VJ, UV, C=smooth_15_over_05, reduce_C_function=np.mean, cmap='Reds', gridsize=40)
plt.plot(x_less, y_less, color='black')
plt.xlabel('V - J')
plt.ylabel('U - V')
plt.title(r'R$_{e, 1.5\mu m}$/R$_{e, 0.5\mu m}$')
plt.grid()

plt.colorbar(hsf1)

plt.subplot(2,2,2)
hsf2 = plt.hexbin(VJ, UV, C=smooth_15_over_1, cmap='Reds', gridsize=40)
plt.plot(x_less, y_less, color='black')
plt.xlabel('V - J')
plt.ylabel('U - V')
plt.title(r'R$_{e, 1.5\mu m}$/R$_{e, 1\mu m}$')
plt.grid()
plt.colorbar(hsf2)

plt.subplot(2,2,3)
hsf3 = plt.hexbin(VJ, UV, C=smooth_2_over_05, cmap='Reds', gridsize=40)
plt.plot(x_less, y_less, color='black')
plt.xlabel('V - J')
plt.ylabel('U - V')
plt.title(r'R$_{e, 2\mu m}$/R$_{e, 0.5\mu m}$')
plt.grid()
plt.colorbar(hsf3)

plt.subplot(2,2,4)
hsf3 = plt.hexbin(VJ, UV, C=smooth_2_over_1, cmap='Reds', gridsize=40)
plt.plot(x_less, y_less, color='black')
plt.xlabel('V - J')
plt.ylabel('U - V')
plt.title(r'R$_{e, 2\mu m}$/R$_{e, 1\mu m}$')
plt.grid()
plt.colorbar(hsf3)

plt.show()

# plt.scatter(rf_277, kpc_277, color='red')
# plt.scatter(rf_444, kpc_444, color='red')
# plt.scatter(1.5 * np.ones(len(interp)), interp, color='red')
# plt.grid()
# plt.show()

# # Create lists
# legac_re_277 = []
# legac_re_444 = []
# ceers_re_277 = []
# ceers_re_444 = []
#
# legac_sigma_re_277 = []
# legac_sigma_re_444 = []
# ceers_sigma_re_277 = []
# ceers_sigma_re_444 = []
#
# # Loop over galaxies
# for galaxy_id in legac['galaxy_id']:
#
#     # Extract galaxy id
#     split = galaxy_id.split('_')
#     id = float(split[1])
#
#     # Find galaxy position in ceers
#     index_ceers = np.where(ceers['LEGA-C ID'] == id)[0][0]
#     index_legac = np.where(legac['galaxy_id'] == galaxy_id)[0][0]
#
#     # Extract parameters
#     re_277_ceers = ceers['Re_277 [arcsecs]'][index_ceers]
#     re_444_ceers = ceers['Re_444 [arcsecs]'][index_ceers]
#     re_277_legac = legac['F277W'][index_legac]
#     re_444_legac = legac['F444W'][index_legac]
#
#     sigma_277_ceers = ceers['sigma_Re_277 [arcsecs]'][index_ceers]
#     sigma_444_ceers = ceers['sigma_Re_444 [arcsecs]'][index_ceers]
#     sigma_277_legac = legac['sigma_F277W'][index_legac]
#     sigma_444_legac = legac['sigma_F444W'][index_legac]
#
#     z_ceers = ceers['z'][index_ceers]
#
#     # Convert from arcsec to kpc
#     dA = cosmo.angular_diameter_distance(z_ceers).value
#     dA *= 10**3
#
#     re_277_ceers *= (np.pi/180) * (1/3600) * dA
#     re_444_ceers *= (np.pi/180) * (1/3600) * dA
#
#     sigma_277_ceers *= (np.pi/180) * (1/3600) * dA
#     sigma_444_ceers *= (np.pi/180) * (1/3600) * dA
#
#     # Append to lists
#     ceers_re_277.append(re_277_ceers)
#     ceers_re_444.append(re_444_ceers)
#     legac_re_277.append(re_277_legac)
#     legac_re_444.append(re_444_legac)
#
#     ceers_sigma_re_277.append(sigma_277_ceers)
#     ceers_sigma_re_444.append(sigma_444_ceers)
#     legac_sigma_re_277.append(sigma_277_legac)
#     legac_sigma_re_444.append(sigma_444_legac)
#
#
# # Plot results
# plt.subplot(1,2,1)
# plt.errorbar(x=legac_re_277, xerr=legac_sigma_re_277, y=ceers_re_277, yerr=ceers_sigma_re_277, fmt='o')
# plt.plot([0,10], [0,10], linestyle='--', color='black')
# plt.xlabel('Self [kpc]')
# plt.ylabel('Marco [kpc]')
# plt.title('F277W')
# plt.xlim(0,10)
# plt.ylim(0,10)
# plt.grid()
#
# plt.subplot(1,2,2)
# plt.errorbar(x=legac_re_444, xerr=legac_sigma_re_444, y=ceers_re_444, yerr=ceers_sigma_re_444, fmt='o')
# plt.plot([0,10], [0,10], linestyle='--', color='black')
# plt.xlabel('Self [kpc]')
# plt.ylabel('Marco [kpc]')
# plt.title('F444W')
# plt.xlim(0,10)
# plt.ylim(0,10)
# plt.grid()
#
# plt.tight_layout()
# plt.show()