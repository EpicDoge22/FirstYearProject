import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from astropy.table import Table
from astropy.io import fits
from astropy.cosmology import FlatLambdaCDM

Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re_Single_Median.dat', delimiter='\t')
cheers_df = pd.read_csv("/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/ReferenceFile", delimiter='\t')

# Open and extrac LEGA-C coordinates
LEGAC_cat = fits.open('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/LEGA-C/legac_dr3_cat.fits', memmap=True)
LEGAC_cat_table = Table(LEGAC_cat[1].data)

# Filter out double galaxies by LEGAC-ID
unique_ids, indices = np.unique(LEGAC_cat_table['ID'], return_index=True)
LEGAC_cat_table = LEGAC_cat_table[indices]

# Obtain LEGA-C ids from fitted single componenet galaxies
legac_ids = []
legac_tag = []

for dirname in os.listdir('/net/wasabi/data2/nkaijser/Galfit/Testing/10 arcseconds cut-out/Without Constraints/F115W'):
    split = dirname.split('_')
    id = split[1]
    legac_ids.append(id)
    legac_tag.append(dirname)

Ra_legac = [LEGAC_cat_table['RA'][LEGAC_cat_table['ID'] == int(id)].value[0] for id in legac_ids]
Dec_legac = [LEGAC_cat_table['DEC'][LEGAC_cat_table['ID'] == int(id)].value[0] for id in legac_ids]

cheers_index_overlap = []
legac_id_overlap = []
legac_tag_overlap = []

for id, tag, Ra, Dec in zip(legac_ids,legac_tag, Ra_legac, Dec_legac):
    matching = np.isclose(Ra, cheers_df['1'], atol=1e-5) & np.isclose(Dec, cheers_df['2'], atol=1e-5)
    cheers_index = np.where(matching==True)[0]
    if len(cheers_index)== 0:
        continue
    for index in cheers_index:
        cheers_index_overlap.append(index)
        legac_id_overlap.append(id)
        legac_tag_overlap.append(tag)

print(cheers_index_overlap)
print(legac_id_overlap)

Ra_cheers = [cheers_df['1'][index] for index in cheers_index_overlap]
Dec_cheers = [cheers_df['2'][index] for index in cheers_index_overlap]

Ra_legac = [LEGAC_cat_table['RA'][LEGAC_cat_table['ID'] == int(id)].value[0] for id in legac_id_overlap]
Dec_legac = [LEGAC_cat_table['DEC'][LEGAC_cat_table['ID'] == int(id)].value[0] for id in legac_id_overlap]

# plt.scatter(Ra_cheers, Dec_cheers, label='Cheers', color='r')
# plt.scatter(Ra_legac, Dec_legac, label='Legacy', color='b', alpha=0.5)
# plt.legend()
# plt.show()

cheers_re_f277w = cheers_df['5'][cheers_index_overlap].values # arcseconds
cheers_re_f444w = cheers_df['15'][cheers_index_overlap].values # arcseconds
cheers_z = cheers_df['3'][cheers_index_overlap].values


legac_re_f115w = [Re_df['F115W'][Re_df['galaxy_id'] == tag] for tag in legac_tag_overlap]
legac_re_f150w = [Re_df['F150W'][Re_df['galaxy_id'] == tag] for tag in legac_tag_overlap]
legac_re_f277w = [Re_df['F277W'][Re_df['galaxy_id'] == tag] for tag in legac_tag_overlap]
legac_re_f444w = [Re_df['F444W'][Re_df['galaxy_id'] == tag] for tag in legac_tag_overlap]


cosmos = FlatLambdaCDM(H0=70, Om0=0.3)
dA = cosmos.angular_diameter_distance(cheers_z).value #Mpc
dA *= 10**3 #kpc

cheers_re_f277w = cheers_re_f277w * (np.pi/180) * (1/3600) * dA
cheers_re_f444w = cheers_re_f444w * (np.pi/180) * (1/3600) * dA

plt.scatter(cheers_re_f277w, cheers_re_f444w, label='marco', color='red')
plt.scatter(legac_re_f277w, legac_re_f444w, label='self', color='blue')
plt.plot([0,6], [0,6], linestyle='--', color='black')
plt.xlabel('F277W')
plt.ylabel('F444W')
plt.legend()
plt.grid()
plt.show()

plt.subplot(1,2,1)
plt.scatter(legac_re_f277w, cheers_re_f277w)
plt.plot([0,6], [0,6], linestyle='--', color='black')
plt.xlabel('Self [kpc]')
plt.ylabel('Marco [kpc]')
plt.title('F277W')
plt.grid()
plt.subplot(1,2,2)
plt.scatter(legac_re_f444w, cheers_re_f444w)
plt.plot([0,6], [0,6], linestyle='--', color='black')
plt.xlabel('Self [kpc]')
plt.ylabel('Marco [kpc]')
plt.title('F444W')
plt.grid()
plt.show()

plt.subplot(2,2,1)
plt.scatter(legac_re_f115w, cheers_re_f277w)
plt.plot([0,7], [0,7], linestyle='--', color='k')
plt.xlabel('F115W (self) [kpc]')
plt.ylabel('F277W (marco) [kpc]')
plt.grid()
plt.subplot(2,2,2)
plt.scatter(legac_re_f150w, cheers_re_f277w)
plt.xlabel('F150W (self) [kpc]')
plt.ylabel('F277W (marco) [kpc]')
plt.plot([0,7], [0,7], linestyle='--', color='k')
plt.grid()
plt.subplot(2,2,3)
plt.scatter(legac_re_f115w, cheers_re_f444w)
plt.xlabel('F115W (self) [kpc]')
plt.ylabel('F444W (marco) [kpc]')
plt.plot([0,7], [0,7], linestyle='--', color='k')
plt.grid()
plt.subplot(2,2,4)
plt.scatter(legac_re_f150w, cheers_re_f444w)
plt.xlabel('F150W (self) [kpc]')
plt.ylabel('F444W (marco) [kpc]')
plt.plot([0,7], [0,7], linestyle='--', color='k')
plt.grid()
plt.show()