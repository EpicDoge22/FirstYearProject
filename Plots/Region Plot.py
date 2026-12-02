import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.table import Table
from regions import Regions
import numpy as np
import pandas as pd
from Functions import Coordinate_Extraction, Corners,Translation, Rotation

plt.rcParams.update({
    'axes.titlesize': 20,       # Title of the axes
    'axes.labelsize': 15,       # X and Y axis labels
    'xtick.labelsize': 10,      # X-axis tick labels
    'ytick.labelsize': 10,      # Y-axis tick labels
    'legend.fontsize': 10,      # Legend font size
    'figure.titlesize': 20      # Figure-wide title (e.g., plt.suptitle)
})


# Read and Open LEGAC fits catalgue
catalogue = fits.open('../LEGA-C/legac_dr3_cat.fits', memmap=True)
# catalogue.info()
cat_table = Table(catalogue[1].data)
# cat_table.info()

# Assign LEGAC coordinates
RA_LEGAC = cat_table['RA']  # Degrees
DEC_LEGAC = cat_table['DEC']  # Degrees

# Open JWST region file
JWST_regions_lw = Regions.read('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/JWST/Region Files/regions_BEST_lw.reg', format='ds9')
# JWST_regions_sw = Regions.read('JWST/Region Files/regions_BEST_sw.reg', format='ds9')
# JWST_regions_miri = Regions.read('JWST/Region Files/regions_BEST_miri.reg', format='ds9')



# Extract coordinates from region files
RA_JWST_lw, DEC_JWST_lw = Coordinate_Extraction(JWST_regions_lw)
# RA_JWST_sw, DEC_JWST_sw = Coordinate_Extraction(JWST_regions_sw)
# RA_JWST_miri, DEC_JWST_miri = Coordinate_Extraction(JWST_regions_miri)

# Plot original regions
plt.scatter(RA_LEGAC, DEC_LEGAC, label='LEGAC')
plt.scatter(RA_JWST_lw, DEC_JWST_lw, label='JWST LW')
# plt.scatter(RA_JWST_sw, DEC_JWST_sw, label='JWST sw')
# plt.scatter(RA_JWST_miri, DEC_JWST_miri, label='JWST miri')
plt.xlabel('Ra [deg]')
plt.ylabel('Dec [deg]')
plt.grid()
plt.gca().invert_xaxis()
plt.legend()
plt.tight_layout()
plt.show()

# Find corners of JWST for long wavelength. LW will be the base for all transformations
lower, upper = Corners(RA_JWST_lw, DEC_JWST_lw, 1)
left, right = Corners(RA_JWST_lw, DEC_JWST_lw, 0)

# Find rotation angle
delta_RA = right[0] - lower[0]
delta_DEC = right[1] - lower[1]
arg = delta_DEC / delta_RA
alpha = np.arctan(arg)

# Translate coordinates
trans_JWST_lw = Translation(RA_JWST_lw, DEC_JWST_lw, lower[0], lower[1])
trans_JWST_sw = Translation(RA_JWST_sw, DEC_JWST_sw, lower[0], lower[1])
trans_JWST_miri = Translation(RA_JWST_miri, DEC_JWST_miri, lower[0], lower[1])
trans_LEGAC = Translation(RA_LEGAC, DEC_LEGAC, lower[0], lower[1])

# Rotate fields
rot_JWST_lw = Rotation(trans_JWST_lw[0], trans_JWST_lw[1], alpha)
rot_JWST_sw = Rotation(trans_JWST_sw[0], trans_JWST_sw[1], alpha)
rot_JWST_miri = Rotation(trans_JWST_miri[0], trans_JWST_miri[1], alpha)
rot_LEGAC = Rotation(trans_LEGAC[0], trans_LEGAC[1], alpha)

# Find new corners
lower_new_lw, upper_new_lw = Corners(rot_JWST_lw[0].tolist(), rot_JWST_lw[1].tolist(), 1)
left_new_lw, right_new_lw = Corners(rot_JWST_lw[0].tolist(), rot_JWST_lw[1].tolist(), 0)
lower_new_sw, upper_new_sw = Corners(rot_JWST_sw[0].tolist(), rot_JWST_sw[1].tolist(), 1)
left_new_sw, right_new_sw = Corners(rot_JWST_sw[0].tolist(), rot_JWST_sw[1].tolist(), 0)

# Plot final translated+rotated fields
# plt.scatter(rot_LEGAC[0], rot_LEGAC[1], label='LEGAC')
# plt.scatter(rot_JWST_lw[0], rot_JWST_lw[1], label='JWST lw')
# plt.scatter(rot_JWST_sw[0], rot_JWST_sw[1], label='JWST sw')
# plt.scatter(rot_JWST_miri[0], rot_JWST_miri[1], label='JWST miri')
# plt.xlabel('RA-prime')
# plt.ylabel('DEC-prime')
# plt.axhline(lower_new_lw[1], label='lo')
# plt.axhline(upper_new_lw[1], label='u', color='black')
# plt.axvline(right_new_lw[0], label='r', color='red')
# plt.axvline(left_new_lw[0], label='le', color='yellow')
# plt.gca().invert_xaxis()
# plt.legend()
# plt.show()


# Find overlap between JWST and LEGAC
RA_LEGAC_overlap = []
DEC_LEGAC_overlap = []

for i in range(len(rot_LEGAC[0])):
    RA = rot_LEGAC[0][i]
    DEC = rot_LEGAC[1][i]
    if (left_new_lw[0] < RA < right_new_lw[0]) and (lower_new_lw[1] < DEC < upper_new_lw[1]):
        RA_LEGAC_overlap.append(RA)
        DEC_LEGAC_overlap.append(DEC)

# Plot overlapping regions
# plt.scatter(rot_JWST_lw[0], rot_JWST_lw[1], label='JWST lw')
# plt.scatter(RA_LEGAC_overlap, DEC_LEGAC_overlap, label='LEGAC')
# plt.xlabel('RA-prime')
# plt.ylabel('DEC-prime')
# plt.gca().invert_xaxis()
# plt.legend()
# plt.show()

# Rotate back the overlapping regions
trans_LEGAC_overlap = Rotation(np.array(RA_LEGAC_overlap), np.array(DEC_LEGAC_overlap), -alpha)

# Translate back the overlapping regions
LEGAC_overlap = Translation(trans_LEGAC_overlap[0], trans_LEGAC_overlap[1], -lower[0], -lower[1])

# Plot original regions with overlap
# plt.scatter(RA_LEGAC, DEC_LEGAC)
# plt.scatter(LEGAC_overlap[0], LEGAC_overlap[1], label='LEGAC')
# plt.scatter(RA_JWST_lw, DEC_JWST_lw, label='JWST lw')
# plt.xlabel('RA')
# plt.ylabel('DEC')
# plt.gca().invert_xaxis()
# plt.legend()
# plt.show()


# Identify overlapping galaxies
RA_LEGAC_rot = np.array(rot_LEGAC[0])
indices = [np.where(RA_LEGAC_rot == RA_LEGAC_overlap_elem)[0][0] for RA_LEGAC_overlap_elem in RA_LEGAC_overlap
           if RA_LEGAC_overlap_elem in RA_LEGAC_rot]

# Get ID from LEGAC catalogue
ID = cat_table['ID']

# Open uvj file
data_uvj = pd.read_csv('../Science Files/uvj_EAZY.dat', delimiter='\t')
uvj_id = data_uvj['id'].copy().to_list()

# Assign overlapping IDs
ID_overlap = [ID[i] for i in indices]

# Compare overlapping IDs with original IDs to find discrepancies
missing_galaxies = np.array([], dtype=np.int32)

for i in range(len(ID_overlap)):
    galaxy_ID = int(ID_overlap[i])
    if galaxy_ID not in uvj_id:
        missing_galaxies = np.append(missing_galaxies, galaxy_ID)

# Identify missing galaxies
# print(missing_galaxies)
