import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import seaborn as sns

plt.rcParams.update({
    'axes.titlesize': 14,  # Title of the axes
    'axes.labelsize': 18,  # X and Y axis labels
    'xtick.labelsize': 16,  # X-axis tick labels
    'ytick.labelsize': 16,  # Y-axis tick labels
    'legend.fontsize': 14,  # Legend font size
    'figure.titlesize': 20  # Figure-wide title (e.g., plt.suptitle)
})

# Read in Re.dat file
Re_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project'
                    '\\FirstYearProject\\Science Files\\Re Final.dat', delimiter='\t')

# Read in LEGA-C file
legac_team_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project'
                            '\\FirstYearProject\\Science Files\\legac_team.cat', comment='#', sep=r'\s+')

# Find star-forming galaxies index
starforming_index = np.where(Re_df['type'] == 'starforming')[0]

# Want to plot colour gradient agains tau, mass and sSFR
# So need tau, stellar mass and SFR
tau = legac_team_df['MAGPHYS_TAU_V']
sSFR = legac_team_df['MAGPHYS_SSFR_2GYR']
Mass = legac_team_df['MAGPHYS_M_STARS']
ID_legac = legac_team_df['ID']

# Extract Re params
ID_cosmos = Re_df['ID'][starforming_index]
ColourGrad = Re_df['grad_2_05'][starforming_index]  # Can change colour gradient here

# Convert colour gradient to log
ColourGrad = np.log10(ColourGrad)

# Make sure there are no np.nan values
mask = np.isnan(ColourGrad)
ColourGrad = ColourGrad[~mask]
starforming_index = starforming_index[~mask]

# Find correct values for star-forming galaxies
ID_cosmos = ID_cosmos[starforming_index]
ColourGrad = ColourGrad[starforming_index]

# Find correct tau, sSFR and mass
tau_overlap = np.array([tau[np.where(ID_legac == id)[0][0]] for id in ID_cosmos])
sSFR_overlap = np.array([sSFR[np.where(ID_legac == id)[0][0]] for id in ID_cosmos])
Mass_overlap = np.array([Mass[np.where(ID_legac == id)[0][0]] for id in ID_cosmos])

# Filter out possible nan values
mask2 = np.isnan(tau_overlap)

ColourGrad = ColourGrad[~mask2]
tau_overlap = tau_overlap[~mask2]
sSFR_overlap = sSFR_overlap[~mask2]
Mass_overlap = Mass_overlap[~mask2]

params = [Mass_overlap, tau_overlap, sSFR_overlap]

# Also set x-labels
labels = [r'log(M$_{\star}/$M$_{\odot}$)', r'$\tau$', r'log(sSFR [yr$^{-1}$])']

# Make plot left to right
# Left gradient vs mass
# Middle gradient vs tau
# Right gradient vs sSFR

fig, ax = plt.subplots(1, 3, figsize=(15, 6))

for i in range(3):

    # Set axis values
    x_value = params[i]
    y_value = ColourGrad

    data = pd.DataFrame({
        'x_value': x_value,
        'y_value': y_value
    })

    # Perform linear regression
    # slope, intercept, r_value, p_value, std_err = linregress(x_value, y_value)

    # Make lines
    # line = slope * x_value + intercept

    # Extract x-label
    x_label = labels[i]

    # Make plot
    ax[i].scatter(x_value, y_value, color='royalblue')
    # ax[i].fill_between(x_value, line - std_err, line + std_err, color='black', alpha=0.5, label=r'1-$\sigma$ CI')
    sns.regplot(x='x_value', y='y_value', data=data, ax=ax[i], color='black', scatter=False,
                ci=68)
    # ax[i].plot(x_value, line, color='black')
    ax[i].set_xlabel(x_label)
    # ax[i].grid()
    ax[i].set_box_aspect(1)

    # Panel specific information
    if i != 0:
        ax[i].set_yticklabels([])
        ax[i].set_ylabel(' ')
    if i == 0:
        ax[i].set_ylabel('R$_\mathrm{e, 2\mu m}$/R$_\mathrm{e, 0.5\mu m}$')

plt.tight_layout()
plt.savefig("Starforming.pdf", bbox_inches='tight', pad_inches=0.1)
