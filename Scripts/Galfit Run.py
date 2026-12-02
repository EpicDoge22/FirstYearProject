import os
import subprocess

path = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'
# crashes = open('Galfit Crashes.txt', 'a')

# Loop over filters
for filters in os.listdir(path):
    path_2 = os.path.join(path, filters)

    # Loop over galaxy directories
    for dirname  in os.listdir(path_2):

        # Define filename and path
        filename = f'{dirname}.feedme'
        dir_path = os.path.join(path_2, dirname)

        # Run galfit
        cmd = ['galfit', filename]
        try:
            subprocess.run(cmd, cwd=dir_path, check=True)
        except subprocess.CalledProcessError:
            # crashes.write(f'{dir_path} failed \n')
            continue

# Open crashed files
# crashes = open('../Files/Galfit Crashes.txt')
# crashes_new = open('Galfit Crashes_new.txt', 'a')
# lines = crashes.readlines()
#
# # Loop over crashed files
# for line in lines:
#
#     # Define path and filename
#     dir_path = line.split(' ')[0]
#     tag = dir_path.split('/')[-1]
#     filename = f'{tag}.feedme'
#
#     # Run galfit
#     cmd = ['galfit', filename]
#
#     try:
#         subprocess.run(cmd, cwd=dir_path, check=True)
#     except subprocess.CalledProcessError:
#         crashes_new.write(f'{dir_path} failed \n')
#         continue
