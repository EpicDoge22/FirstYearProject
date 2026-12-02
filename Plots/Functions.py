import numpy as np
from scipy.integrate import quad

# Sort by quiescent and starburst galaxies
def sorting_hat(UmV, VmJ, constant, x, y):
    cond_1 = np.logical_and(VmJ < x[1], UmV > y[0])
    cond_2 = np.logical_and(np.logical_and(x[1] < VmJ, VmJ < x[2]), UmV > y[2])
    cond_3 = np.logical_and(np.logical_and(x[1] < VmJ, VmJ < x[2]), UmV > 0.88 * VmJ + constant)
    return np.logical_or(np.logical_or(cond_1, cond_2), cond_3)


# Extract Ra and Dec from region files
def Coordinate_Extraction(region_file):
    RA_list = []
    DEC_list = []
    for region in region_file:
        vertex = region.vertices

        # Extract RA and DEC to relevant list
        RA_values = vertex.ra.deg
        DEC_values = vertex.dec.deg

        # Flatten RA and DEC and append to RA and DEC list:
        for RA, DEC in zip(RA_values, DEC_values):
            RA_list.append(RA)
            DEC_list.append(DEC)

    return RA_list, DEC_list


# Find the corners in a region
def Corners(RA_array, DEC_array, RA):
    if RA == 0:
        RA_min, RA_max = min(RA_array), max(RA_array)
        index_min, index_max = RA_array.index(RA_min), RA_array.index(RA_max)
        DEC_min, DEC_max = DEC_array[index_min], DEC_array[index_max]


    else:
        DEC_min, DEC_max = min(DEC_array), max(DEC_array)
        index_min, index_max = DEC_array.index(DEC_min), DEC_array.index(DEC_max)
        RA_min, RA_max = RA_array[index_min], RA_array[index_max]

    Coord_min, Coord_max = [RA_min, DEC_min], [RA_max, DEC_max]

    return Coord_min, Coord_max


# Translate the region to a new origin
def Translation(RA, DEC, RA_min, DEC_min):
    RA_trans = RA - RA_min
    DEC_trans = DEC - DEC_min
    return RA_trans, DEC_trans

# Rotate the region around the origin
def Rotation(RA, DEC, theta):
    # Alpha is negative, because you rotate back
    rot_RA = RA * np.cos(-theta) - DEC * np.sin(-theta)
    rot_DEC = RA * np.sin(-theta) + DEC * np.cos(-theta)
    return rot_RA, rot_DEC

