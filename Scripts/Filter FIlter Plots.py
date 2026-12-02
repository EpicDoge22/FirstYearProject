import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Load data
filters = ['F814W', 'F115W', 'F150W', 'F277W', 'F444W']
Re_df = pd.read_csv('/FirstYearProject/Science Files/Re Final Test.dat', delimiter='\t')
# N_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/N_Single_Median.dat', delimiter='\t')

# Filter out 'unknown' types
# Clean type column and filter out 'unknown'
Re_df['type'] = Re_df['type'].str.lower()
mask_valid = ~Re_df['type'].isin(['unknown', ''])
Re_df = Re_df[mask_valid].reset_index(drop=True)
# N_df = N_df[mask_valid].reset_index(drop=True)

# Define colors explicitly
type_colors = {'starforming': 'blue', 'quiescent': 'red'}
types = [t for t in Re_df['type'].unique() if t in type_colors]

# Define adjacent filter pairs
filter_pairs = [('F814W', 'F115W'), ('F115W', 'F150W'), ('F150W', 'F277W'), ('F277W', 'F444W')]

# === FIGURE 1: Re comparisons ===
fig_re, axes_re = plt.subplots(nrows=2, ncols=2, figsize=(10, 8))
fig_re.subplots_adjust(hspace=0.3, wspace=0.3)

for i, (f1, f2) in enumerate(filter_pairs):
    ax = axes_re.flat[i]
    x = Re_df[f1]
    y = Re_df[f2]
    xerr = Re_df[f'sigma_{f1}']
    yerr = Re_df[f'sigma_{f2}']

    if len(types) > 0:
        for t in types:
            mask = Re_df['type'] == t
            ax.errorbar(x[mask], y[mask], xerr=xerr[mask], yerr=yerr[mask],
                        fmt='o', alpha=0.7, label=f'Type {t}', color=type_colors[t])
    else:
        ax.errorbar(x, y, xerr=xerr, yerr=yerr, fmt='o', alpha=0.7)

    ax.plot([0, 10], [0, 10], linestyle='--', color='black')
    ax.set_xlabel(f'{f1} Re [kpc]')
    ax.set_ylabel(f'{f2} Re [kpc]')
    ax.grid(True)
    # ax.set_xlim([0, 10])
    # ax.set_ylim([0, 10])
    if i == 0 and len(types) > 0:
        ax.legend(title='Galaxy Type')

fig_re.suptitle('Re Comparisons Between Filters', fontsize=16)
plt.tight_layout(rect=[0, 0, 1, 0.97])  # leaves space for title

# # === FIGURE 2: Sérsic n comparisons ===
# fig_n, axes_n = plt.subplots(nrows=2, ncols=2, figsize=(10, 8))
# fig_n.subplots_adjust(hspace=0.3, wspace=0.3)
#
# for i, (f1, f2) in enumerate(filter_pairs):
#     ax = axes_n.flat[i]
#     x = N_df[f1]
#     y = N_df[f2]
#     xerr = N_df[f'sigma_{f1}']
#     yerr = N_df[f'sigma_{f2}']
#
#     if len(types) > 0:
#         for t in types:
#             mask = Re_df['type'] == t
#             ax.errorbar(x[mask], y[mask], xerr=xerr[mask], yerr=yerr[mask],
#                         fmt='o', alpha=0.7, label=f'Type {t}', color=type_colors[t])
#     else:
#         ax.errorbar(x, y, xerr=xerr, yerr=yerr, fmt='o', alpha=0.7)
#
#     ax.plot([0, 6], [0, 6], linestyle='--', color='black')
#     ax.set_xlabel(f'{f1} Sérsic n')
#     ax.set_ylabel(f'{f2} Sérsic n')
#     ax.grid(True)
#     ax.set_xlim([0, 6])
#     ax.set_ylim([0, 6])
#     if i == 0 and len(types) > 0:
#         ax.legend(title='Galaxy Type')
#
# fig_n.suptitle('Sérsic Index n Comparisons Between Filters', fontsize=16)
# plt.tight_layout(rect=[0, 0, 1, 0.97])

plt.show()
