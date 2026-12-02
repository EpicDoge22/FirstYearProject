import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Open files
Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')

filters = ['F814W', 'F115W', 'F150W', 'F277W', 'F444W']
wavelengths_obs = [0.814, 1.15, 1.498, 2.771, 4.434]

Z = Re_df['z']
Mass = Re_df['StellarMass']

bins = 7

symbols = ['o', 'v', '^', '<', '>', 's', 'p', "*"]

quiescent_index = np.where(Re_df['type'] == 'quiescent')[0]
starforming_index = np.where(Re_df['type'] == 'starforming')[0]

xmin, xmax = -0.4, 0.5
ymin, ymax = -0.2, 1.5

fig, ax = plt.subplots(1, 2, figsize=(8, 6))

for i in range(2):

    # Set star-forming or quiescent
    # Also set colour
    if i == 0:
        index = starforming_index
        name = 'Star-forming'
        color = 'blue'
    else:
        index = quiescent_index
        name = 'Quiescent'
        color = 'red'

    mass_type = Mass[index]
    mass_bins = np.linspace(np.min(mass_type), np.max(mass_type), bins + 1)

    for j in range(len(mass_bins) - 1):
        mass_min = mass_bins[j]
        mass_max = mass_bins[j + 1]
        mass_mask = (mass_type >= mass_min) & (mass_type < mass_max)

        mass = mass_type[mass_mask]

        re_tot = []
        lambda_rest_tot = []

        for k in range(len(filters)):
            filter = filters[k]
            re = Re_df[filter][index]
            re = re[mass_mask]
            re = np.log10(re)

            z = Z[index]
            z = z[mass_mask]

            lambda_array = wavelengths_obs[k] * np.ones(len(re))
            lambda_rest = lambda_array / (1 + z)
            lambda_rest = np.log10(lambda_rest)

            re_med = np.mean(re)
            lambda_rest_med = np.mean(lambda_rest)

            re_tot.append(re_med)
            lambda_rest_tot.append(lambda_rest_med)


        # Make plots
        ax[i].scatter(lambda_rest_tot, re_tot, color=color, marker=symbols[j], s=50,
                      label=fr"{np.round(mass_min,1)} < log(M$_{{\star}}$/M$_{{\odot}}$) < {np.round(mass_max,1)}")
        ax[i].plot(lambda_rest_tot, re_tot, color=color, marker=symbols[j], linestyle='--')
        ax[i].legend()
        ax[i].set_xlabel(r'log($\lambda_{\mathrm{rest}} [\mu m]$)')

        if i == 0:
            ax[i].set_ylabel(r'log(R$_{\mathrm{e}}$ [kpc])')

        if i == 1:
            ax[i].set_yticklabels([])

        ax[i].set_xlim(xmin=xmin, xmax=xmax)
        ax[i].set_ylim(ymin=ymin, ymax=ymax)
        ax[i].set_box_aspect(1)
        ax[i].grid()
        ax[i].set_title(name)

plt.tight_layout()
plt.show()