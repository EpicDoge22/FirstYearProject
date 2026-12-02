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

# Open files
Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')

# Constants
gradients = ['grad_2_1', 'grad_2_05', 'grad_1_05']
quiescent_index = np.where(Re_df['type'] == 'quiescent')[0]

# Extract mass and age
Mass = Re_df['StellarMass'][quiescent_index]
Age = Re_df['Age'][quiescent_index]

# Extract Colour gradients
Re_2_over_1_q = Re_df[gradients[0]][quiescent_index]
Re_2_over_05_q = Re_df[gradients[1]][quiescent_index]
Re_1_over_05_q = Re_df[gradients[2]][quiescent_index]

# Convert to log10 space
Re_2_over_1_q = np.log10(Re_2_over_1_q)
Re_2_over_05_q = np.log10(Re_2_over_05_q)
Re_1_over_05_q = np.log10(Re_1_over_05_q)

# Extract size and convert to log10
Re_1_micron = Re_df['1micron'][quiescent_index]
Re_1_micron = np.log10(Re_1_micron)

# Collect in lists
Gradients = [Re_1_over_05_q, Re_2_over_1_q]
params = [Age, Mass]

# Make plots
fig, ax = plt.subplots(2, 2, figsize=(8, 8))
#
# # Loop over gradients and params
# # Gradient index
for i in range(2):

    # Param index
    for j in range(2):




        # Extract param
        x_value = params[j]

        if j ==1:
            xmin, xmax = 9.8, 11.8
            mask = (x_value >= xmin) & (x_value <= xmax)
            x_value = x_value[mask]

        # Extract Gradient
        y_value = Gradients[i]

        if j==1:
            y_value = y_value[mask]

        data = pd.DataFrame({
            'x_value': x_value,
            'y_value': y_value,
        })



        # Make plots
        sns.regplot(x='x_value', y='y_value', data=data, ax=ax[i, j], color='black', scatter=False,
                    ci=68)
        ax[i, j].scatter(x_value, y_value, color='red')
        # ax[i, j].plot(x_value, line, color='black')
        # ax[i, j].grid()
        ax[i, j].set_box_aspect(1)

        # Set panel specific information
        if i == 0 and j == 0:
            ax[i, j].set_xticklabels([])
            ax[i, j].set_ylabel(r'log(R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu m}}$)')
            ax[i, j].set_xlabel(' ')

        if i == 0 and j == 1:
            ax[i, j].set_yticklabels([])
            ax[i, j].set_xticklabels([])
            ax[i, j].set_xlabel(' ')
            ax[i, j].set_ylabel(' ')

            if j==1:
                ax[i, j].set_xlim(xmin=xmin, xmax=xmax)

        if i == 1 and j == 0:
            ax[i, j].set_ylabel(r'log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}}$)')
            ax[i, j].set_xlabel(r'Age [Gyr]')

        if i == 1 and j == 1:
            ax[i, j].set_yticklabels([])
            ax[i, j].set_xlabel(r'log(M$_{\star}/$M$_{\odot}$)')
            ax[i, j].set_ylabel(' ')
            if j==1:
                ax[i, j].set_xlim(xmin=xmin, xmax=xmax)


plt.tight_layout()
fig.subplots_adjust(wspace=0.05, hspace=-0.05)
# plt.show()
plt.savefig("Quiescent.pdf", bbox_inches='tight', pad_inches=0.1)

# # Make complete panel with size, mass and age
# fig, ax = plt.subplots(3, 3, figsize=(12, 10))
#
# x_label = [r'Log(R$_{\mathrm{e, 1 \mu m}}$ [kpc])',
#            r'Age [Gyr]',
#            r'log(M$_{\star}/$M$_{\odot}$)']
#
# y_labels = [r'Log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 0.5\mu m}})$',
#             r'Log(R$_{\mathrm{e, 1\mu m}}$/R$_{\mathrm{e, 0.5\mu }})$',
#             r'Log(R$_{\mathrm{e, 2\mu m}}$/R$_{\mathrm{e, 1\mu m}})$']
#
# # Loop over Size, Age, Mass
# for i in range(len(params)):
#
#     # Loop over 1/05, 2/1, \
#     for j in range(len(Gradients)):
#         # Extract parameter and gradient
#         x_param = params[i]
#         y_param = Gradients[j]
#
#         # Make plots
#         ax[j, i].scatter(x_param, y_param, color='red', alpha=0.5)
#
#         # Set labels
#         if j == 2:
#             ax[j, i].set_xlabel(x_label[i])
#
#         if i == 0:
#             ax[j, i].set_ylabel(y_labels[j])
#
#         if i != 0:
#             ax[j, i].set_yticklabels([])
#
#         if j != 2:
#             ax[j, i].set_xticklabels([])
#
#         # Set limits
#         if j == 0:
#             ax[j, i].set_ylim(ymin=-0.5, ymax=0.5)
#
#         if j == 1:
#             ax[j, i].set_ylim(ymin=-0.8, ymax=0.4)
#
#         if j == 2:
#             ax[j, i].set_ylim(ymin=-0.2, ymax=0.7)
#
#         if i == 2:
#             ax[j, i].set_xlim(xmin=9.5, xmax=12)
#
#         ax[j, i].set_box_aspect(1)
#         ax[j, i].grid()
#
# plt.tight_layout()
# plt.show()
