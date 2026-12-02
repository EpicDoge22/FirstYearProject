import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

Re_df = pd.read_csv(
    'C:\\Users\\noahk\\OneDrive\\Documents\\Leiden\\MSc\\First Research Project\\FirstYearProject\\Science Files\\Re Final.dat',
    delimiter='\t')

# Parameters for arrays
filters = ['F115W', 'F150W', 'F277W', 'F444W']

# Set up for quiescent or starforming
quiescent_index = np.where(Re_df['type'] == 'quiescent')[0]
starforming_index = np.where(Re_df['type'] == 'starforming')[0]


for j in range(len(filters)):

    fig, ax = plt.subplots(1, 2, figsize=(8, 4))
    for i in range(2):

        if i == 0:
            index = starforming_index
            name = 'Star-forming'
            color = 'blue'
        else:
            index = quiescent_index
            name = 'Quiescent'
            color = 'red'

        x_param = Re_df[filters[j]][index]
        x_param = np.log10(x_param)
        y_param = Re_df[f'{filters[j]}_chi2_red'][index]

        ax[i].scatter(x_param, y_param, color=color, alpha=0.5)
        ax[i].set_xlabel(r'Log$_{10}$(R$_\mathrm{e}$)')

        if i == 0:
            ax[i].set_ylabel(r'$\chi^2 / \nu$')

        ax[i].set_ylim(ymin=0)
        ax[i].set_title(name)
        ax[i].set_box_aspect(1)
        ax[i].grid()

    plt.suptitle(filters[j])
plt.show()
