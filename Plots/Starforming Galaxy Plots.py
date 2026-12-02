import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess
from scipy.stats import bootstrap

plt.rcParams.update({
    'axes.titlesize': 24,       # Title of the axes
    'axes.labelsize': 19,       # X and Y axis labels
    'xtick.labelsize': 16,      # X-axis tick labels
    'ytick.labelsize': 16,      # Y-axis tick labels
    'legend.fontsize': 14,      # Legend font size
    'figure.titlesize': 22      # Figure-wide title (e.g., plt.suptitle)
})
# Load data
Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat',
                    delimiter='\t')
legac_team_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/legac_team.cat',
                            comment='#', sep=r'\s+')

# Parameters
gradients = ['grad_2_1', 'grad_2_05', 'grad_1_05']

# Create a mapping from ID to index in legac_team_df for fast lookup
legac_id_to_idx = pd.Series(legac_team_df.index.values, index=legac_team_df['ID']).to_dict()

# Prepare lists for plotting
Re_2_over_05_sf = []
Re_2_over_1_sf = []
Re_1_over_05_sf = []
tau = []
SFR = []
Mass = []

# Loop once through Re_df
for i, row in Re_df.iterrows():
    if row['type'] != 'starforming':
        continue

    id_ = row['ID']
    idx_legac = legac_id_to_idx.get(id_, None)
    if idx_legac is None:
        continue

    if np.isnan(row[gradients[0]]) or np.isnan(row[gradients[1]]) or np.isnan(row[gradients[2]]):
        continue

    Re_2_over_05_sf.append(row[gradients[1]])
    Re_2_over_1_sf.append(row[gradients[0]])
    Re_1_over_05_sf.append(row[gradients[2]])
    tau.append(legac_team_df.at[idx_legac, 'MAGPHYS_TAU_V'])
    SFR.append(legac_team_df.at[idx_legac, 'MAGPHYS_SFR_2GYR'])
    Mass.append(legac_team_df.at[idx_legac, 'MAGPHYS_M_STARS'])

# Convert to numpy arrays for plotting convenience
Re_2_over_05_sf = np.array(Re_2_over_05_sf)
Re_2_over_1_sf = np.array(Re_2_over_1_sf)
Re_1_over_05_sf = np.array(Re_1_over_05_sf)
Gradients = [Re_2_over_05_sf,  Re_1_over_05_sf, Re_2_over_1_sf]
labels = [r'R$_\mathrm{e, 2\mu m}$/R$_\mathrm{e, 0.5\mu m}$', r'R$_\mathrm{e, 1\mu m}$/R$_\mathrm{e, 0.5\mu m}$', r'R$_\mathrm{e, 2\mu m}$/R$_\mathrm{e, 1\mu m}$']
tau = np.array(tau)
SFR = np.array(SFR)
Mass = np.array(Mass)


def binned_running_mean_bootstrap_scipy(x, y, bin_width, confidence_level=0.68, n_resamples=1000):
    x = np.asarray(x)
    y = np.asarray(y)

    if len(x) != len(y):
        raise ValueError("x and y must be the same length")

    # Remove NaNs
    valid = ~np.isnan(x) & ~np.isnan(y)
    x = x[valid]
    y = y[valid]

    # Bin edges
    xmin, xmax = np.min(x), np.max(x)
    bins = np.arange(xmin, xmax + bin_width, bin_width)

    bin_centers = []
    y_means = []
    y_errors = []

    bin_indices = np.digitize(x, bins)

    for i in range(1, len(bins)):
        in_bin = bin_indices == i
        y_bin = y[in_bin]
        x_bin = x[in_bin]

        if len(y_bin) > 1:
            # Compute mean
            y_mean = np.mean(y_bin)

            # Compute bootstrap confidence interval (symmetric error)
            res = bootstrap(
                (y_bin,),  # data tuple
                np.mean,
                vectorized=False,
                n_resamples=n_resamples,
                confidence_level=confidence_level,
                method='basic',
                random_state=42,
            )
            err = (res.confidence_interval.high - res.confidence_interval.low) / 2

            bin_centers.append(np.mean(x_bin))
            y_means.append(y_mean)
            y_errors.append(err)

    return np.array(bin_centers), np.array(y_means), np.array(y_errors)

for i in range(len(Gradients)):

    # Calculate runnignmeans for tau, SFR and mass
    tau_bin, Re_tau_bin, sigma_Re_tau = binned_running_mean_bootstrap_scipy(tau, Gradients[i], bin_width=1, confidence_level=0.68, n_resamples=500)
    SFR_bin, Re_SFR_bin, sigma_Re_SFR = binned_running_mean_bootstrap_scipy(SFR, Gradients[i], bin_width=0.5, confidence_level=0.68, n_resamples=500)
    Mass_bin, Re_Mass_bin, sigma_Re_Mass = binned_running_mean_bootstrap_scipy(Mass, Gradients[i], bin_width=0.5, confidence_level=0.68, n_resamples=500)

    # Convert to log10
    Re_tau_bin, sigma_Re_tau = np.log10(Re_tau_bin), np.abs(1/np.log(10) * sigma_Re_tau/ Re_tau_bin)
    Re_SFR_bin, sigma_Re_SFR = np.log10(Re_SFR_bin), np.abs(1 / np.log(10) * sigma_Re_SFR/ Re_SFR_bin)
    Re_Mass_bin, sigma_Re_Mass = np.log10(Re_Mass_bin), np.abs(1 / np.log(10) * sigma_Re_Mass / Re_Mass_bin)


    # Gradient panel
    fig, axs = plt.subplots(2,2, figsize=(10,8))

    # optical depth
    axs[0,0].scatter(tau, np.log10(Gradients[i]), color='royalblue')
    axs[0,0].errorbar(tau_bin, Re_tau_bin, yerr=sigma_Re_tau, color='black', marker='o', capsize=5, linestyle='--')
    axs[0,0].set_xlim(xmin=0)
    axs[0,0].set_ylim(ymin=-1)
    axs[0,0].set_xlabel(r'$\tau$')
    axs[0,0].set_ylabel(f'log({labels[i]})')
    # axs[0,0].yscale('log')
    axs[0,0].grid()
    axs[0,0].set_box_aspect(1)

    # SFR
    axs[0,1].scatter(SFR, np.log10(Gradients[i]), color='royalblue')
    axs[0,1].errorbar(SFR_bin, Re_SFR_bin, yerr=sigma_Re_SFR, color='black', marker='o', capsize=5, linestyle='--')
    axs[0,1].set_xlim(xmin=-1)
    axs[0,1].set_ylim(ymin=-1)
    axs[0,1].set_xlabel(r'log(SFR [M$_{\odot}$ yr$^{-1}$])')
    # axs[0,1].ylabel(f'log({labels[i]})')
    # axs[0,1].yscale('log')
    axs[0,1].grid()
    axs[0, 1].set_box_aspect(1)

    # Stellar mass
    axs[1,0].scatter(Mass, np.log10(Gradients[i]), color='royalblue')
    axs[1,0].errorbar(Mass_bin, Re_Mass_bin, yerr=sigma_Re_Mass, color='black', marker='o', capsize=5, linestyle='--')
    axs[1,0].set_xlim(xmin=8.5)
    axs[1,0].set_ylim(ymin=-1)
    axs[1,0].set_xlabel(r'log(M$_{\star}/$M$_{\odot}$)')
    axs[1,0].set_ylabel(f'log({labels[i]})')
    # axs[1,0].yscale('log')
    axs[1,0].grid()
    axs[1, 0].set_box_aspect(1)

    # SFR vs Mass with smoothing over gradient
    smooth1 = lowess(np.log10(Gradients[i]), SFR, frac=0.6, return_sorted=False)
    sc = axs[1,1].scatter(Mass, SFR, c=smooth1, cmap='Blues')
    axs[1,1].set_xlabel(r'log(M$_{\star}/$M$_{\odot}$)')
    axs[1,1].set_ylabel(r'log(SFR [M$_{\odot}$ yr$^{-1}$])')
    axs[1,1].set_xlim(xmin=8.5)
    axs[1,1].set_ylim(ymin=-1)
    fig.colorbar(sc, label=f'log({labels[i]})', ax=axs[1,1])
    axs[1,1].grid()
    axs[1,1].set_box_aspect(1)

    plt.tight_layout()
    plt.show()