import numpy as np
from astropy.io import fits
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize, LogNorm
from astropy.stats import sigma_clipped_stats

filters = ['F115W', 'F150W', 'F277W', 'F444W']
test_galaxies = [
    'o038_95419', 'o039_236682', 'o121_144958', 'o091_122025', 'o023_208838',
    'o063_125749', 'o038_96616', 'o086_118377', 'o092_112505', 'o035_181530',
    'o043_138643', 'o135_38461', 'o058_123142', 'o085_120532', 'o121_142793',
    'o166_89072', 'o046_132660', 'o015_209935'
]

# Split galaxies into groups of 3
galaxy_groups = [test_galaxies[i:i + 3] for i in range(0, len(test_galaxies), 3)]

for group_idx, galaxy_group in enumerate(galaxy_groups):  # Loop over each 3-galaxy group
    fig, axes = plt.subplots(3, 4, figsize=(10, 7))  # 3 rows × 4 columns

    for i, galaxy_id in enumerate(galaxy_group):  # Iterate over the 3 galaxies in the group
        for j, filter_name in enumerate(filters):  # Iterate over 4 filters
            path_bkg = f'/net/wasabi/data2/legac/NIRCam_cutouts/{filter_name}/{filter_name}_{galaxy_id}.fits'
            path_no_bkg = f'/net/wasabi/data2/nkaijser/Galfit/Testing/10 arcseconds cut-out/{filter_name}/{galaxy_id}/science.fits'

            try:
                hdu_bkg = fits.open(path_bkg)
                hdu_no_bkg = fits.open(path_no_bkg)

                bkg_image = hdu_bkg[1].data
                no_bkg_image = hdu_no_bkg[0].data

                dif = bkg_image - no_bkg_image

                stats3 = sigma_clipped_stats(dif, sigma=5.0)

                f = 5
                norm3 = Normalize(vmin=-f * stats3[-1], vmax=f * stats3[-1])

                axes[i, j].imshow(bkg_image, cmap='gray_r', norm=LogNorm())
                if j == 0:
                    axes[i, j].set_ylabel(galaxy_id, fontsize=10)  # Label first column with galaxy ID
                axes[i, j].set_xticks([])
                axes[i, j].set_yticks([])
                axes[i, j].set_title(f'{filter_name}', fontsize=8)
            except FileNotFoundError:
                axes[i, j].axis('off')  # Hide axes for missing data

    plt.suptitle(f'Figure {group_idx + 1}: Galaxies {group_idx * 3 + 1} - {group_idx * 3 + len(galaxy_group)}', fontsize=12)
    plt.tight_layout()
    plt.show()
