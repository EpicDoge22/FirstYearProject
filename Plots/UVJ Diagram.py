import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from Functions import sorting_hat

plt.rcParams.update({
    'axes.titlesize': 20,       # Title of the axes
    'axes.labelsize': 17,       # X and Y axis labels
    'xtick.labelsize': 12,      # X-axis tick labels
    'ytick.labelsize': 12,      # Y-axis tick labels
    'legend.fontsize': 12,      # Legend font size
    'figure.titlesize': 20      # Figure-wide title (e.g., plt.suptitle)
})

# Relevant lines for quiescent vs starburst
x_less, y_less = np.array([-0.3, 0.69, 1.5, 1.5]), np.array([1.3, 1.3, 2.01, 2.5])
x_greater, y_greater = np.array([-0.3, 0.806, 1.5, 1.5]), np.array([1.3, 1.3, 1.91, 2.5])

# Open .dat file and make lists
data = pd.read_csv('../Science Files/uvj_EAZY.dat', delimiter='\t')
z_less = data[data['z'] < 1].copy()
z_greater = data[data['z'] > 1].copy()


quiescent_less = z_less[sorting_hat(z_less['UmV'], z_less['VmJ'], 0.69, x_less, y_less)]
quiescent_greater = z_greater[sorting_hat(z_greater['UmV'], z_greater['VmJ'], 0.59, x_greater, y_greater)]
starburst_less = z_less[~sorting_hat(z_less['UmV'], z_less['VmJ'], 0.69, x_less, y_less)]
starburst_greater = z_greater[~sorting_hat(z_greater['UmV'], z_greater['VmJ'], 0.59, x_greater, y_greater)]

# Make plots
fig, axs = plt.subplots(1,2,figsize=(8, 4))
plt.subplot(1, 2, 1)
plt.scatter(quiescent_less['VmJ'], quiescent_less['UmV'], label='Quiescent', color='red')
plt.scatter(starburst_less['VmJ'], starburst_less['UmV'], label='Starforming', color='royalblue')
plt.plot(x_less, y_less, color='black')
plt.xlabel('$V-J$')
plt.ylabel('$U-V$')
plt.title(r'$z < 1.0$')
plt.xlim(-0.2, 2.5)
plt.ylim(0,2.5)
plt.legend(loc='lower left', ncol=2)
plt.grid()
axs[0].set_box_aspect(1)

plt.subplot(1, 2, 2)
plt.scatter(quiescent_greater['VmJ'], quiescent_greater['UmV'], label='Quiescent', color='red')
plt.scatter(starburst_greater['VmJ'], starburst_greater['UmV'], label='Starforming', color='royalblue')
plt.plot(x_greater, y_greater, color='black')
plt.xlabel('$V-J$')
# plt.ylabel('U-V')
plt.title(r'$z > 1.0$')
plt.xlim(-0.2, 2.5)
plt.ylim(0,2.5)
plt.grid()
axs[1].set_box_aspect(1)

plt.tight_layout()
plt.show()

# Add new column to classify starburst or quiescent
# data['Type'] = 'starburst'
# data.loc[quiescent_less.index, 'Type'] = 'quiescent'
# data.loc[quiescent_greater.index, 'Type'] = 'quiescent'
#
# # Save under orignal .dat file
# data.to_csv('uvj_EAZY.dat', sep='\t', index=False)
