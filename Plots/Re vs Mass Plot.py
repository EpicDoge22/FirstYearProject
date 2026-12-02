import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess

plt.rcParams.update({
    'axes.titlesize': 20,       # Title of the axes
    'axes.labelsize': 15,       # X and Y axis labels
    'xtick.labelsize': 12,      # X-axis tick labels
    'ytick.labelsize': 12,      # Y-axis tick labels
    'legend.fontsize': 10,      # Legend font size
    'figure.titlesize': 20      # Figure-wide title (e.g., plt.suptitle)
})

# Open files
Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', delimiter='\t')
legac_team_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/legac_team.cat', comment='#', sep=r'\s+')

# Extract Parameters
Re_1 = Re_df['1micron']
Re_2 = Re_df['2micron']
Grad_2_05 = Re_df['grad_2_05']
Grad_2_1 = Re_df['grad_2_1']
Grad_1_05 = Re_df['grad_1_05']
Stellar_mass = legac_team_df['MAGPHYS_M_STARS']
z = Re_df['z']
ID_cosmos = Re_df['ID']
ID_legac = legac_team_df['ID']

# Find overlapping stellar mass
Mass = np.array([Stellar_mass[np.where(ID_legac == id)[0][0]] for id in ID_cosmos])

# Set up for quiescent or starforming
quiescent = np.where(Re_df['type'] == 'quiescent')[0]
starforming = np.where(Re_df['type'] == 'starforming')[0]

# Seperate masses and Res
Re_1_q = Re_1[quiescent]
Re_2_q = Re_2[quiescent]
Grad_2_05_q = Grad_2_05[quiescent]
Grad_2_1_q = Grad_2_1[quiescent]
Grad_1_05_q = Grad_1_05[quiescent]
Mass_q = Mass[quiescent]

Re_1_sf = Re_1[starforming]
Re_2_sf = Re_2[starforming]
Grad_2_05_sf = Grad_2_05[starforming]
Grad_2_1_sf = Grad_2_1[starforming]
Grad_1_05_sf = Grad_1_05[starforming]
Mass_sf = Mass[starforming]


fig, (ax1, ax2) = plt.subplots(1,2)
ax1.scatter(Mass_sf, np.log10(Re_1_sf), color= 'royalblue', label='Star-forming')
ax1.set_xlabel(r'log(M$_\star$/M$_{\odot}$)')
ax1.set_ylabel(r'log(R$_{\mathrm{e, 1\mu m}}$ [kpc])')
# ax1.yscale('log')
# ax1.legend(loc='upper left')
ax1.grid()
ax1.set_xlim(xmin=8.5)
ax1.set_ylim(ymin=-0.2)
ax1.set_box_aspect(1)
ax1.set_title('Star-forming')

ax2.scatter(Mass_q, np.log10(Re_1_q), color= 'red', label='Quiescent')
ax2.set_xlabel(r'log(M$_\star$/M$_{\odot}$)')
# ax2.ylabel(r'R$_{\mathrm{e, 1\mu m}}$ [kpc]')
# ax2.yscale('log')
# ax2.legend(loc='upper left')
ax2.grid()
ax2.set_title('Quiescent')
ax2.set_xlim(xmin=9.5)
ax2.set_ylim(ymin=-0.2)
ax2.set_box_aspect(1)

plt.tight_layout()
plt.show()
