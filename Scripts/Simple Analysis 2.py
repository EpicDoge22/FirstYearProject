import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set up
filters = ['F814W', 'F115W', 'F150W', 'F277W', 'F444W']
Re_int_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re_Ceers.dat', delimiter='\t')
Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re.dat', delimiter='\t')
colors = ['blue', 'red']

# Set up wavelength, qui, sb
wavelength = np.array([0.814, 1.15, 1.498, 2.771, 4.434]) # micrometers
quiescent = np.where(Re_int_df['type'] == 'quiescent')[0]
starburst = np.where(Re_int_df['type'] == 'starforming')[0]

# Plot lambda vs Re for each filter and population
for i, filter_name in enumerate(filters):
    # Quiescent points (only add label once)
    plt.scatter(np.full_like(Re_int_df[filter_name][quiescent], wavelength[i]),
                Re_int_df[filter_name][quiescent], color=colors[1], alpha=0.7,
                label='Quiescent' if i == 0 else "")

    # Starburst points (only add label once)
    plt.scatter(np.full_like(Re_int_df[filter_name][starburst], wavelength[i]),
                Re_int_df[filter_name][starburst], color=colors[0], alpha=0.7,
                label='Starforming' if i == 0 else "")

plt.xlabel(r'$\lambda$ [$\mu$m]')
plt.ylabel(f'Re [kpc]')
plt.grid()
plt.legend(loc='best')
# plt.title('20x20 arcsecs Full BKG fitted')
plt.show()


# Plot Re single vs Re double
fig, axes = plt.subplots(2, 2)
flat_axes = axes.flatten()
for i in range(1,5):
    ax = flat_axes[i-1]
    ax.scatter(Re_df[filters[i]], Re_int_df[filters[i]])
    ax.plot([0,10], [0,10], linestyle='--', color='black')
    ax.set_xlabel(r'R$_{e, psf}$ [kpc]')
    ax.set_ylabel(r'R$_{e, no psf}$ [kpc]')
    ax.grid()
    ax.set_title(filters[i])

plt.tight_layout()
# plt.suptitle('20x20 arcsecs Full BKG fitted')
plt.show()
