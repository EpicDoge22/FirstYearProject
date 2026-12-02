import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess
from scipy.stats import bootstrap
from matplotlib.ticker import LogLocator, NullFormatter

plt.rcParams.update({
    'axes.titlesize': 24,       # Title of the axes
    'axes.labelsize': 19,       # X and Y axis labels
    'xtick.labelsize': 16,      # X-axis tick labels
    'ytick.labelsize': 16,      # Y-axis tick labels
    'legend.fontsize': 14,      # Legend font size
    'figure.titlesize': 22      # Figure-wide title (e.g., plt.suptitle)
})

# Open files
Re_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat', delimiter='\t')
age_met_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\age_met_cat.dat', delimiter='\t', header=None)[0]
met_gradients_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\gradient_cat.dat', delimiter='\t', header=None)[0]
legac_team_df = pd.read_csv('C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\legac_team.cat', comment='#', sep=r'\s+')

# Helper function to safely convert substrings to float
def safe_float(s):
    try:
        return float(s.strip())
    except:
        return np.nan

# Constants
gradients = ['grad_2_1', 'grad_2_05', 'grad_1_05']

# Extract parameters from age metallicity catalogue
ids = [safe_float(row[12:18]) for row in age_met_df]
age = [safe_float(row[93:111]) for row in age_met_df]
FeH = [safe_float(row[150:169]) for row in age_met_df]

# Extract parameters from metallicity gradients
ids_grad = [safe_float(row[0:11].strip().split('_')[-1]) for row in met_gradients_df]
gradient_age = [safe_float(row[110:133]) for row in met_gradients_df]
gradient_FeH = [safe_float(row[307:329]) for row in met_gradients_df]

# Legac team parameters
ids_legac = legac_team_df['ID'].values
mass_stellar = legac_team_df['MAGPHYS_M_STARS'].values

# Initialize lists
Re_2_over_05_q, Re_2_over_1_q, Re_1_over_05_q = [], [], []
FeH_grad, Age_grad, Mass_q, Age, Fe_abundance = [], [], [], [], []

# Populate data
for i, row in Re_df.iterrows():
    galaxy_id = row['ID']

    try:
        index_grad = ids_grad.index(galaxy_id)
        index_legac = list(ids_legac).index(galaxy_id)
        index_age = ids.index(galaxy_id)
        index_met = ids.index(galaxy_id)
    except ValueError:
        continue

    if np.isnan(row[gradients[0]]) or np.isnan(row[gradients[1]]) or np.isnan(row[gradients[2]]):
        continue


    # Extract values
    Re_2_over_05_q.append(row[gradients[1]])
    Re_2_over_1_q.append(row[gradients[0]])
    Re_1_over_05_q.append(row[gradients[2]])
    FeH_grad.append(gradient_FeH[index_grad])
    Age_grad.append(gradient_age[index_grad])
    Mass_q.append(mass_stellar[index_legac])
    Age.append(age[index_age])
    Fe_abundance.append(FeH[index_met])

# Convert to numpy arrays
Re_2_over_05_q = np.array(Re_2_over_05_q)
Re_2_over_1_q = np.array(Re_2_over_1_q)
Re_1_over_05_q = np.array(Re_1_over_05_q)
FeH_grad = np.array(FeH_grad)
Age_grad = np.array(Age_grad)
Mass_q = np.array(Mass_q)
Age = np.array(Age)
Fe_abundance = np.array(Fe_abundance)

smooth_age = lowess(Age_grad, FeH_grad, frac=0.6, return_sorted=False)
smooth_FeH = lowess(FeH_grad, Age_grad, frac=0.6, return_sorted=False)

# Plotting helper
# First Figure
fig, axs = plt.subplots(2,3,figsize=(12, 6))
plt.subplot(2, 3, 1)
plt.scatter(np.log10(Re_2_over_05_q),FeH_grad, c=smooth_age, cmap='Reds')
# plt.xlabel(r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$')
plt.ylabel('log(FeH Gradient)')
# plt.xscale('log')
plt.grid()
axs[0,0].set_box_aspect(1)

plt.subplot(2, 3, 2)
plt.scatter(np.log10(Re_1_over_05_q), FeH_grad, c=smooth_age, cmap='Reds')
# plt.xlabel(r'R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$')
# plt.xscale('log')
plt.grid()
axs[0,1].set_box_aspect(1)

plt.subplot(2, 3, 3)
plt.scatter(np.log10(Re_2_over_1_q), FeH_grad, c=smooth_age, cmap='Reds')
# plt.xlabel(r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$')
# plt.xscale('log')
plt.grid()
plt.colorbar(label='log(Age Gradient)')
# ax = plt.gca()
# ax.xaxis.set_major_locator(LogLocator(base=10.0))
# ax.xaxis.set_minor_locator(LogLocator(base=10.0, subs=[], numticks=10))  # No minor ticks
# ax.xaxis.set_minor_formatter(NullFormatter())  # Hide any minor labels if they sneak in
axs[0,2].set_box_aspect(1)

plt.subplot(2, 3, 4)
plt.scatter(np.log10(Re_2_over_05_q),Age_grad, c=smooth_FeH, cmap='Reds')
plt.xlabel(r'log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$)')
plt.ylabel('log(Age Gradient)')
# plt.xscale('log')
plt.grid()
axs[1,0].set_box_aspect(1)

plt.subplot(2, 3, 5)
plt.scatter(np.log10(Re_1_over_05_q), Age_grad, c=smooth_FeH, cmap='Reds')
plt.xlabel(r'log(R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$)')
# plt.xscale('log')
plt.grid()
axs[1,1].set_box_aspect(1)

plt.subplot(2, 3, 6)
plt.scatter(np.log10(Re_2_over_1_q), Age_grad, c=smooth_FeH, cmap='Reds')
plt.xlabel(r'log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$)')
# plt.xscale('log')
plt.grid()
plt.colorbar(label='log(FeH Gradient)')
ax = plt.gca()
# ax.xaxis.set_major_locator(LogLocator(base=10.0))
# ax.xaxis.set_minor_locator(LogLocator(base=10.0, subs=[], numticks=10))  # No minor ticks
# ax.xaxis.set_minor_formatter(NullFormatter())  # Hide any minor labels if they sneak in
axs[1,2].set_box_aspect(1)

plt.subplots_adjust(wspace=0, hspace=0)
plt.tight_layout(pad=0)
plt.show()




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

# Age vs Colour gradient and Mass vs Colour Gradient panel
age_bin_1, Re_bin_age_1, sigma_Re_age_1 = binned_running_mean_bootstrap_scipy(Age, Re_2_over_05_q, bin_width=1, confidence_level=0.68, n_resamples=500)
age_bin_2, Re_bin_age_2, sigma_Re_age_2 = binned_running_mean_bootstrap_scipy(Age, Re_1_over_05_q, bin_width=1, confidence_level=0.68, n_resamples=500)
age_bin_3, Re_bin_age_3, sigma_Re_age_3 = binned_running_mean_bootstrap_scipy(Age, Re_2_over_1_q, bin_width=1, confidence_level=0.68, n_resamples=500)

mass_bin_1, Re_bin_mass_1, sigma_Re_mass_1 = binned_running_mean_bootstrap_scipy(Mass_q, Re_2_over_05_q, bin_width=0.2, confidence_level=0.68, n_resamples=500)
mass_bin_2, Re_bin_mass_2, sigma_Re_mass_2 = binned_running_mean_bootstrap_scipy(Mass_q, Re_1_over_05_q, bin_width=0.2, confidence_level=0.68, n_resamples=500)
mass_bin_3, Re_bin_mass_3, sigma_Re_mass_3 = binned_running_mean_bootstrap_scipy(Mass_q, Re_2_over_1_q, bin_width=0.2, confidence_level=0.68, n_resamples=500)

# Convert colour gradients to log10 values
Re_bin_age_1, sigma_Re_age_1 = np.log10(Re_bin_age_1), np.abs(1/np.log(10) * sigma_Re_age_1/ Re_bin_age_1)
Re_bin_age_2, sigma_Re_age_2 = np.log10(Re_bin_age_2), np.abs(1/np.log(10) * sigma_Re_age_2/ Re_bin_age_2)
Re_bin_age_3, sigma_Re_age_3 = np.log10(Re_bin_age_3), np.abs(1/np.log(10) * sigma_Re_age_3/ Re_bin_age_3)

Re_bin_mass_1, sigma_Re_mass_1 = np.log10(Re_bin_mass_1), np.abs(1/np.log(10) * sigma_Re_mass_1/ Re_bin_mass_1)
Re_bin_mass_2, sigma_Re_mass_2 = np.log10(Re_bin_mass_2), np.abs(1/np.log(10) * sigma_Re_mass_2/ Re_bin_mass_2)
Re_bin_mass_3, sigma_Re_mass_3 = np.log10(Re_bin_mass_3), np.abs(1/np.log(10) * sigma_Re_mass_3/ Re_bin_mass_3)

fig, axs = plt.subplots(3, 2, figsize=(8, 10))
# Age Panel
plt.subplot(3,2,1)
plt.scatter(Age, np.log10(Re_2_over_05_q), color='red')
plt.errorbar(age_bin_1, Re_bin_age_1, yerr=sigma_Re_age_1, color='black', marker='o', capsize=5, linestyle='--')
# plt.xlabel('Age [Gyr]')
plt.ylabel(r'log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$)')
plt.xlim(xmin=1)
# plt.ylim(ymin=0)
plt.grid()
axs[0,0].set_box_aspect(1)

plt.subplot(3,2,3)
plt.scatter(Age, np.log10(Re_1_over_05_q), color='red')
plt.errorbar(age_bin_2, Re_bin_age_2,yerr=sigma_Re_age_3, color='black', marker='o', capsize=5, linestyle='--')
# plt.xlabel('Age [Gyr]')
plt.ylabel(r'log(R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$)')
plt.xlim(xmin=1)
# plt.ylim(ymin=0)
plt.grid()
axs[1,0].set_box_aspect(1)

plt.subplot(3,2,5)
plt.scatter(Age, np.log10(Re_2_over_1_q), color='red')
plt.errorbar(age_bin_3, Re_bin_age_3,yerr=sigma_Re_age_3, color='black', marker='o', capsize=5, linestyle='--')
plt.xlabel('Age [Gyr]')
plt.ylabel(r'log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$)')
# plt.yscale('log')
plt.xlim(xmin=1)
# plt.ylim(ymin=0)
plt.grid()
axs[2,0].set_box_aspect(1)

# Mass Panel
plt.subplot(3,2,2)
plt.scatter(Mass_q, np.log10(Re_2_over_05_q), color='red')
plt.errorbar(mass_bin_1, Re_bin_mass_1, yerr=sigma_Re_mass_1, color='black', marker='o', capsize=5, linestyle='--')
# plt.xlabel(r'log(M$_*/$M$_{\odot}$)')
# plt.ylabel(r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$')
# plt.yscale('log')
plt.xlim(xmin=10.3)
# plt.ylim(ymin=0)
plt.grid()
axs[0,1].set_box_aspect(1)

plt.subplot(3,2,4)
plt.scatter(Mass_q, np.log10(Re_1_over_05_q), color='red')
plt.errorbar(mass_bin_2, Re_bin_mass_2, yerr=sigma_Re_mass_2, color='black', marker='o', capsize=5, linestyle='--')
# plt.xlabel(r'log(M$_*/$M$_{\odot}$)')
# plt.ylabel(r'R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$')
# plt.yscale('log')
plt.xlim(xmin=10.3)
# plt.ylim(ymin=0)
plt.grid()
axs[1,1].set_box_aspect(1)

plt.subplot(3,2,6)
plt.scatter(Mass_q, np.log10(Re_2_over_1_q), color='red')
plt.errorbar(mass_bin_3, Re_bin_mass_3, yerr=sigma_Re_mass_3, color='black', marker='o', capsize=5, linestyle='--')
plt.xlabel(r'log(M$_\star/$M$_{\odot}$)')
# plt.ylabel(r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$')
plt.xlim(xmin=10.3)
# plt.ylim(ymin=0)
plt.grid()
axs[2,1].set_box_aspect(1)

plt.tight_layout()
plt.show()



# # Second Figure
# smooth_2_05_age = lowess(Re_2_over_05_q, Re_2_over_1_q, frac=0.6, return_sorted=False)
# smooth_2_1_age = lowess(Re_2_over_1_q, Re_2_over_05_q, frac=0.6, return_sorted=False)
# smooth_2_05_FeH = lowess(Re_2_over_05_q, Re_2_over_1_q, frac=0.6, return_sorted=False)
# smooth_2_1_FeH = lowess(Re_2_over_1_q, Re_2_over_05_q, frac=0.6, return_sorted=False)
#
# plt.figure(figsize=(10, 7))
# plt.subplot(2, 2, 1)
# plot_scatter(Age_grad, Re_2_over_05_q, smooth_2_1_age, 'log(Age Gradient)', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$', xscale='linear')
# plt.yscale('log')
# plt.subplot(2, 2, 2)
# plot_scatter(Age_grad, Re_2_over_1_q, smooth_2_05_age, 'log(Age Gradient)', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$', xscale='linear')
# plt.yscale('log')
# plt.subplot(2, 2, 3)
# plot_scatter(FeH_grad, Re_2_over_05_q, smooth_2_1_FeH, 'log(FeH Gradient)', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$', xscale='linear')
# plt.yscale('log')
# plt.subplot(2, 2, 4)
# plot_scatter(FeH_grad, Re_2_over_1_q, smooth_2_05_FeH, 'log(FeH Gradient)', r'R$_{\mathrm{e, 2\mu m}}$/R$_{e\mathrm{, 1\mu m}}$', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$', xscale='linear')
# plt.yscale('log')
# plt.tight_layout()
# plt.show()

# Third Figure
# smooth_2_05_age = lowess(Re_2_over_05_q, Age_grad, frac=0.6, return_sorted=False)
# smooth_2_1_age = lowess(Re_2_over_1_q, Age_grad, frac=0.6, return_sorted=False)
# smooth_1_05_age = lowess(Re_1_over_05_q, Age_grad, frac=0.6, return_sorted=False)
#
# plt.figure(figsize=(18, 5))
# plt.subplot(1, 3, 1)
# plot_scatter(FeH_grad, Age_grad, smooth_2_05_age, 'log(FeH Gradient)', 'log(Age Gradient)', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$', xscale='linear')
# plt.subplot(1, 3, 3)
# plot_scatter(FeH_grad, Age_grad, smooth_2_1_age, 'log(FeH Gradient)', 'log(Age Gradient)', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$', xscale='linear')
# plt.subplot(1, 3, 2)
# plot_scatter(FeH_grad,Age_grad, smooth_1_05_age, 'log(FeH Gradient)', 'log(Age Gradient0)', r'R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$', xscale='linear')
# plt.tight_layout()
# plt.show()

# Fourth Figure
# smooth_2_05_mass = lowess(Re_2_over_05_q, Mass_q, frac=0.6, return_sorted=False)
# smooth_2_1_mass = lowess(Re_2_over_1_q, Mass_q, frac=0.6, return_sorted=False)
# smooth_1_05_mass = lowess(Re_1_over_05_q, Mass_q, frac=0.6, return_sorted=False)
#
# plt.figure(figsize=(18, 5))
# plt.subplot(1, 3, 1)
# plot_scatter(FeH_grad, Mass_q, smooth_2_05_mass, 'log(FeH Gradient)', r'log(M$_*$ / M$_{\odot}$)', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$', xscale='linear')
# plt.subplot(1, 3, 3)
# plot_scatter(FeH_grad, Mass_q, smooth_2_1_mass, 'log(FeH Gradient)', 'log(M$_*$ / M$_{\odot}$)', r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$', xscale='linear')
# plt.subplot(1, 3, 2)
# plot_scatter(FeH_grad, Mass_q, smooth_1_05_mass, 'log(FeH Gradient)', 'log(M$_*$ / M$_{\odot}$)', r'R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$', xscale='linear')
# plt.tight_layout()
# plt.show()


# Bin FeH from -0.8 till 0.4 in 0.2
# bins_FeH = np.arange(-0.8, 0.6, 0.2)
# bin_indices_FeH = np.digitize(Fe_abundance, bins_FeH)
# bin_centres_FeH = 0.5 * (bins_FeH[:-1] + bins_FeH[1:])
# Re_2_over_05_q_means_FeH = []
# Re_2_over_1_q_means_FeH = []
# Re_1_over_05_q_means_FeH = []
#
# for i in range(1, len(bins_FeH)):
#     Re_2_over_05_in_bin_FeH = Re_2_over_05_q[bin_indices_FeH == i]
#     Re_2_over_1_in_bin_FeH = Re_2_over_1_q[bin_indices_FeH == i]
#     Re_1_over_05_in_bin_FeH = Re_1_over_05_q[bin_indices_FeH == i]
#
#     Re_2_over_05_q_means_FeH.append(np.mean(Re_2_over_05_in_bin_FeH))
#     Re_2_over_1_q_means_FeH.append(np.mean(Re_2_over_1_in_bin_FeH))
#     Re_1_over_05_q_means_FeH.append(np.mean(Re_1_over_05_in_bin_FeH))
#
# #### FeH vs Colour Gradient
# plt.figure(figsize=(14, 4))
# plt.subplot(1, 3, 1)
# plt.scatter(Fe_abundance, Re_2_over_05_q, color='red')
# plt.plot(bin_centres_FeH,Re_2_over_05_q_means_FeH, color='black', marker='o', label='bin mean')
# plt.xlabel('log(FeH)')
# plt.ylabel(r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$')
# # plt.ylim(ymax=1.5)
# plt.legend()
# plt.grid()
#
# plt.subplot(1, 3, 3)
# plt.scatter(Fe_abundance, Re_2_over_1_q, color='red')
# plt.plot(bin_centres_FeH,Re_2_over_1_q_means_FeH, color='black', marker='o', label='bin mean')
# plt.xlabel('log(FeH)')
# plt.ylabel(r'R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$')
# # plt.ylim(ymax=2.5)
# plt.legend()
# plt.grid()
#
# plt.subplot(1, 3, 2)
# plt.scatter(Fe_abundance, Re_1_over_05_q, color='red')
# plt.plot(bin_centres_FeH,Re_1_over_05_q_means_FeH, color='black', marker='o', label='bin mean')
# plt.xlabel('log(FeH)')
# plt.ylabel(r'R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$')
# plt.grid()
# plt.legend()
# plt.tight_layout()
# plt.show()


