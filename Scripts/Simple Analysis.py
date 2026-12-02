import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read data from file
Re_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Re_Single_Median.dat', delimiter='\t')
N_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/N_Single_Median.dat', delimiter='\t')
# Q_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Q.dat', delimiter='\t')
# Mag_df = pd.read_csv('/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/Mag.dat', delimiter='\t')

# Define filters, corresponding wavelengths, and marker styles
filters = ['F115W', 'F150W', 'F277W', 'F444W', 'F814W']
wavelengths = [1.15, 1.50, 2.77, 4.44, 0.83]  # Wavelengths in micrometers
types = Re_df['type'].unique()  # Get unique types
markers = ['o', 's', '^']  # Define different markers for each type
colors = ['red', 'green', 'blue']  # Define different colors for each type

# Start plotting
plt.figure(figsize=(10, 6))

for filt, wl in zip(filters, wavelengths):
    for t, marker, color in zip(types, markers, colors):
        # Filter data for the current type
        type_data = Re_df[Re_df['type'] == t]
        Re_values = type_data[filt]
        sigma_values = type_data[f'sigma_{filt}']

        # Plot with error bars for this type
        plt.errorbar(
            x=np.full(len(Re_values), wl),  # Place points at the wavelength
            y=Re_values,
            yerr=sigma_values,
            fmt=marker,  # Use specific marker
            color=color,
            capsize=4,
            label=f'{t} - {filt} ({wl} μm)'
        )

# Customize the plot
plt.xlabel(r'$\lambda$ [$\mu$m]', fontsize=12)
plt.ylabel(r'$R_e$ [kpc]', fontsize=12)
plt.title(r'Half-Light Radius $R_e$ vs Wavelength $\lambda$', fontsize=14)
# plt.legend(title="Type - Filter (Wavelength)", fontsize=10, loc='best')
plt.grid(True, linestyle='--', alpha=0.6)
plt.xlim(0, 5)  # Ensure the x-axis spans 0 to 5 micrometers
plt.tight_layout()

# Show the plot
plt.show()

###############################################################

# Start plotting
plt.figure(figsize=(10, 6))

for filt, wl in zip(filters, wavelengths):
    for t, marker, color in zip(types, markers, colors):
        # Filter data for the current type
        type_data = N_df[N_df['type'] == t]
        Re_values = type_data[filt]
        sigma_values = type_data[f'sigma_{filt}']

        # Plot with error bars for this type
        plt.errorbar(
            x=np.full(len(Re_values), wl),  # Place points at the wavelength
            y=Re_values,
            yerr=sigma_values,
            fmt=marker,  # Use specific marker
            color=color,
            capsize=4,
            label=f'{t} - {filt} ({wl} μm)'
        )

# Customize the plot
plt.xlabel(r'$\lambda$ [$\mu$m]', fontsize=12)
plt.ylabel(r'N [-]', fontsize=12)
plt.title(r'Sérsic Index N vs Wavelength $\lambda$', fontsize=14)
# plt.legend(title="Type - Filter (Wavelength)", fontsize=10, loc='best')
plt.grid(True, linestyle='--', alpha=0.6)
plt.xlim(0, 5)  # Ensure the x-axis spans 0 to 5 micrometers
plt.tight_layout()

# Show the plot
plt.show()


###############################################################

# # Start plotting
# plt.figure(figsize=(10, 6))
#
# for filt, wl in zip(filters, wavelengths):
#     for t, marker, color in zip(types, markers, colors):
#         # Filter data for the current type
#         type_data = Q_df[Q_df['type'] == t]
#         Re_values = type_data[filt]
#         sigma_values = type_data[f'sigma_{filt}']
#
#         # Plot with error bars for this type
#         plt.errorbar(
#             x=np.full(len(Re_values), wl),  # Place points at the wavelength
#             y=Re_values,
#             yerr=sigma_values,
#             fmt=marker,  # Use specific marker
#             color=color,
#             capsize=4,
#             label=f'{t} - {filt} ({wl} μm)'
#         )
#
# # Customize the plot
# plt.xlabel(r'$\lambda$ [$\mu$m]', fontsize=12)
# plt.ylabel(r'q [-]', fontsize=12)
# plt.title(r'Axis Ratio Q vs Wavelength $\lambda$', fontsize=14)
# # plt.legend(title="Type - Filter (Wavelength)", fontsize=10, loc='best')
# plt.grid(True, linestyle='--', alpha=0.6)
# plt.xlim(0, 5)  # Ensure the x-axis spans 0 to 5 micrometers
# plt.tight_layout()
#
# # Show the plot
# plt.show()



###############################################################

# Start plotting
# plt.figure(figsize=(10, 6))
#
# for filt, wl in zip(filters, wavelengths):
#     for t, marker, color in zip(types, markers, colors):
#         # Filter data for the current type
#         type_data = Mag_df[Mag_df['type'] == t]
#         Re_values = type_data[filt]
#         sigma_values = type_data[f'sigma_{filt}']
#
#         # Plot with error bars for this type
#         plt.errorbar(
#             x=np.full(len(Re_values), wl),  # Place points at the wavelength
#             y=Re_values,
#             yerr=sigma_values,
#             fmt=marker,  # Use specific marker
#             color=color,
#             capsize=4,
#             label=f'{t} - {filt} ({wl} μm)'
#         )
#
# # Customize the plot
# plt.xlabel(r'$\lambda$ [$\mu$m]', fontsize=12)
# plt.ylabel(r'Mag [-]', fontsize=12)
# plt.title(r'Magnitude vs Wavelength $\lambda$', fontsize=14)
# # plt.legend(title="Type - Filter (Wavelength)", fontsize=2, loc='best')
# plt.grid(True, linestyle='--', alpha=0.6)
# plt.xlim(0, 5)  # Ensure the x-axis spans 0 to 5 micrometers
# plt.gca().invert_yaxis()
# plt.tight_layout()
#
# # Show the plot
# plt.show()
