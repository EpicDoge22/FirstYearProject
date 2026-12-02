from astropy.io import fits
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os
import shutil
from statsmodels.nonparametric.smoothers_lowess import lowess
from scipy.interpolate import Rbf
from matplotlib.colors import Normalize, LogNorm
from astropy.stats import sigma_clipped_stats
from collections import Counter
from scipy.stats import bootstrap
import seaborn as sns
from scipy.stats import norm
# df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final.dat', delimiter='\t')
# df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/LEGAC_CEERS_overlap.dat', delimiter='\t')
# z = df['z']
#
# count_less = 0
# count_great = 0
# count = 0

data = np.random.rand(10, 10)
fig, ax = plt.subplots()
im = ax.imshow(data)

# Manual colorbar placement
cax = fig.add_axes([0.0, 0.05, 0.6, 0.02])  # x0, y0, width, height
cbar = fig.colorbar(im, cax=cax, orientation='horizontal')
cbar.set_label("Intensity")
plt.tight_layout()
plt.show()

# np.random.seed(42)
# df = pd.DataFrame({
#     'group': np.repeat(['A', 'B'], 100),
#     'value': np.concatenate([
#         np.random.normal(loc=0, scale=1, size=100),
#         np.random.normal(loc=1, scale=1.5, size=100)
#     ])
# })
#
# plt.figure(figsize=(8, 6))
#
# # Violin plot (distribution)
# sns.violinplot(x='group', y='value', data=df, inner=None, color='lightgray')
#
# # Scatter plot (individual points, jittered)
# sns.stripplot(x='group', y='value', data=df, color='black', size=4, jitter=True)
#
# plt.title("Combined Violin and Scatter Plot")
# plt.show()




# for filter in ['F115W', 'F150W', 'F277W', 'F444W']:
    # df = pd.read_csv(f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/{filter}_Results_Final.dat', delimiter='\t')
    # doubles = []
    # for id in df['ID']:
    #     index = np.where(df['ID'] == id)[0]
    #     if len(index) < 2:
    #         continue
    #
    #     if id in doubles:
    #         continue
    #
    #     doubles.append(id)
    #
    # for id in doubles:
    #     index = np.where(df['ID'] == id)[0]
    #     obs1 = df['obs_num'][index[0]]
    #     obs2 = df['obs_num'][index[1]]
    #
    #     path1 = f'/net/wasabi/data2/nkaijser/Galfit/ScienceRun/{filter}/{obs1}_{id}/{id}.fits'
    #     path2 = f'/net/wasabi/data2/nkaijser/Galfit/ScienceRun/{filter}/{obs2}_{id}/{id}.fits'
    #
    #     hdul1 = fits.open(path1)
    #     hdul2 = fits.open(path2)
    #
    #     science1 = hdul1[1].data
    #     science2 = hdul2[1].data
    #
    #     model1 = hdul1[2].data
    #     model2 = hdul2[2].data
    #
    #     res1 = hdul1[3].data
    #     res2 = hdul2[3].data
    #
    #     plt.figure(figsize=(10,10))
    #     plt.subplot(2,3,1)
    #     plt.imshow(science1, origin='lower',  norm=Normalize())
    #     plt.title(f'{filter}: {obs1}_{id}')
    #     plt.subplot(2,3,2)
    #     plt.imshow(model1, origin='lower',  norm=Normalize())
    #     plt.subplot(2,3,3)
    #     plt.imshow(res1, origin='lower',  norm=Normalize())
    #     plt.subplot(2,3,4)
    #     plt.imshow(science2, origin='lower',  norm=Normalize())
    #     plt.title(f'{filter}: {obs2}_{id}')
    #     plt.subplot(2,3,5)
    #     plt.imshow(model2, origin='lower',  norm=Normalize())
    #     plt.subplot(2,3,6)
    #     plt.imshow(res2, origin='lower',  norm=Normalize())
    #     plt.tight_layout()
    #     plt.show()



# with (open('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/F444W_Results_Final.dat', 'r')
#       as fin, open('F444W_Results_Final.dat', 'w') as fout):
#     for line in fin:
#         # Strip leading/trailing whitespace, then split on any whitespace, and join with tab
#         parts = line.strip().split()
#         fout.write('\t'.join(parts) + '\n')



# def sort_and_split_obs_id(input_file, output_file):
#     with open(input_file, 'r') as f:
#         lines = f.readlines()
#
#     # Handle header
#     header = lines[0].strip()
#     data_lines = lines[1:]
#
#     # Sort by ID (the part after "_")
#     def extract_id(line):
#         obs_id = line.strip().split()[0]
#         try:
#             _, id_ = obs_id.split('_')
#             return int(id_)
#         except ValueError:
#             return float('inf')
#
#     sorted_data = sorted(data_lines, key=extract_id)
#
#     # Split obs_id into two columns: obs and id
#     processed_lines = []
#     for line in sorted_data:
#         parts = line.strip().split()
#         obs_id = parts[0]
#         try:
#             obs, id_ = obs_id.split('_')
#             new_parts = [obs, id_] + parts[1:]
#             processed_lines.append('  '.join(new_parts) + '\n')
#         except ValueError:
#             # If obs_id is malformed, keep it unchanged
#             processed_lines.append(line)
#
#     # Modify header accordingly
#     header_parts = header.split()
#     if len(header_parts) > 0:
#         header_parts = ['obs_num', 'ID'] + header_parts[1:]
#     new_header = '  '.join(header_parts) + '\n'
#
#     # Write output
#     with open(output_file, 'w') as f:
#         f.write(new_header)
#         f.writelines(processed_lines)
#
# # Example usage:
# sort_and_split_obs_id('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/F444W Results Final.dat', 'F444W_Results_Final.dat')


# path1 = f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/'
# filters = ['F115W', 'F150W', 'F277W', 'F444W']
#
# for filter in filters:
#     path2 = f'{path1}/{filter} Results Final.dat'
#     Filter_df = pd.read_csv(path2, delimiter='\t')
#
#     obs_num = []
#     ID = []
#
#     for tag in Filter_df['galaxy_id']:
#         split = tag.split('_')
#
#         obs_num.append(split[0])
#         ID.append(split[1])
#
#     # Count occurrences
#     counter = Counter(ID)
#
#     # Get duplicates
#     duplicates = [item for item, count in counter.items() if count > 1]
#
#     print("Duplicates:", duplicates)




# age_met_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/age_met_cat.dat', delimiter='\t',header=None)[0]
# legac_team_cat_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/legac_team.cat', comment='#', sep=r'\s+')
# print(legac_team_cat_df['ID'])

# # Load the peculiarities list
# peculiarities_path = '/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Removed Peculiarities.xlsx'
# skipped_path = '/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/skipped_dirs.txt'
#
# peculiarities = pd.read_excel(peculiarities_path)
# skipped = pd.read_csv(skipped_path, header=None, delimiter='\t')
#
# for file in skipped[0]:
#     split = file.split('_')
#     filter = split[0]
#     obs_nm = split[1]
#     galaxy_nm = split[2]
#
#     path = f'/net/wasabi/data2/nkaijser/Galfit/ScienceRun/{filter}/{obs_nm}_{galaxy_nm}'
#     if os.path.exists(path):
#         shutil.rmtree(path)
#
# for tag, reason in zip(peculiarities['Tag'], peculiarities['Reason']):
#     if reason=='DO NOT REMOVE':
#         continue
#
#     for filter in ['F115W', 'F150W', 'F277W', 'F444W']:
#
#         file = f'/net/wasabi/data2/nkaijser/Galfit/ScienceRun/{filter}/{tag}'
#         if os.path.exists(file):
#             shutil.rmtree(file)





# # File to store removed entries and reasons
# removed_path = '/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Removed Peculiarities.xlsx'
# if os.path.exists(removed_path):
#     removed_df = pd.read_excel(removed_path)
# else:
#     removed_df = pd.DataFrame(columns=["Tag", "Reason"])
#
# # Define filter info with expected image shape
# filters = {
#     'F115W': (320, 320),
#     'F150W': (320, 320),
#     'F277W': (160, 160),
#     'F444W': (160, 160),
# }
#
# # Track tags to remove
# tags_to_remove = []
#
# for tag in peculiarities[0][1:]:
#     split = tag.split('_')
#     galaxy = split[1]
#
#     images = {}
#
#     # Load FITS data for each filter
#     for flt, shape in filters.items():
#         fits_path = f'/net/wasabi/data2/nkaijser/Galfit/ScienceRun/{flt}/{tag}/{galaxy}.fits'
#         try:
#             with fits.open(fits_path) as hdul:
#                 images[flt] = {
#                     'data': hdul[1].data,
#                     'model': hdul[2].data,
#                     'res': hdul[3].data,
#                 }
#         except Exception:
#             print(f'{flt} DNE')
#             images[flt] = {
#                 'data': np.zeros(shape),
#                 'model': np.zeros(shape),
#                 'res': np.zeros(shape),
#             }
#
#     # Plot images
#     plt.figure(figsize=(15, 8))
#     i = 1
#     for flt in filters:
#         for img_type in ['data', 'model', 'res']:
#             plt.subplot(2, 6, i)
#             plt.imshow(images[flt][img_type], origin='lower')
#             plt.title(f'{flt} {img_type}')
#             plt.axis('off')
#             i += 1
#
#     plt.tight_layout()
#     plt.suptitle(tag)
#     plt.show()
#
#     # Ask whether to remove the tag
#     response = input(f"Remove '{tag}' from peculiarities? (y/[n]): ").strip().lower()
#     if response == 'y':
#         reason = input("Enter reason for removal: ").strip()
#         removed_df.loc[len(removed_df)] = [tag, reason]
#         tags_to_remove.append(tag)
#
# # Remove tags and update files
# if tags_to_remove:
#     # Update peculiarities file
#     updated_peculiarities = peculiarities[~peculiarities[0].isin(tags_to_remove)]
#     updated_peculiarities.to_excel(peculiarities_path, index=False, header=False)
#
#     # Save removed entries
#     removed_df.to_excel(removed_path, index=False)
#
#     print(f"\nRemoved {len(tags_to_remove)} entries.")
#     print(f"Updated peculiarities file saved to:\n{peculiarities_path}")
#     print(f"Removal log with reasons saved to:\n{removed_path}")
# else:
#     print("No entries removed.")

# Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/Re Final Test.dat', delimiter='\t')
# filters = ['F115W', 'F150W', 'F277W', 'F444W']
# path1 = f'/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Science Files/'
# for filter in filters:
#     Filter_df = pd.read_csv(f'{path1}/{filter} Results Final.dat', delimiter='\t')
#
#     for i in range(len(Filter_df['galaxy_id'])):
#         N = Filter_df['N'][i]
#
#         if N != 8.0:
#             continue
#
#         tag = Filter_df['galaxy_id'][i]
#         split = tag.split('_')
#         obs_nm = split[0]
#         id = split[1]
#
#         path = f'/net/wasabi/data2/nkaijser/Galfit/ScienceRun/{filter}/{tag}/{id}.fits'
#
#         hdul = fits.open(path)
#
#         data = hdul[1].data
#         model = hdul[2].data
#         res = hdul[3].data
#
#         mean1, median1, std1 = sigma_clipped_stats(data, sigma = 3.0)
#         mean2, median2, std2 = sigma_clipped_stats(model, sigma=3.0)
#         mean3, median3, std3 = sigma_clipped_stats(res, sigma=3.0)
#
#         norm1 = Normalize(vmin=-3 * std1, vmax=3 * std1)
#         norm2 = Normalize(vmin=-3 * std2, vmax=3 * std2)
#         norm3 = Normalize(vmin=-3 * std3, vmax=3 * std3)
#
#
#         plt.figure(figsize=(12, 8))
#         plt.subplot(1,3,1)
#         plt.imshow(data, origin='lower')#, cmap='gray_r', norm=norm1)
#         plt.subplot(1,3,2)
#         plt.imshow(model, origin='lower')#, cmap='gray_r', norm=norm2)
#         plt.subplot(1,3,3)
#         plt.imshow(res, origin='lower')#, cmap='gray_r', norm=norm3)
#
#         plt.suptitle(f'{filter} {tag}: Re={N:.2f}')
#         plt.tight_layout()
#         plt.show()

