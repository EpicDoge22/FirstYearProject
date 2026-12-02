import os
import shutil

path = '/net/wasabi/data2/nkaijser/Galfit/ScienceRun'
filters = ['F115W', 'F150W', 'F277W', 'F444W']
constraint_path = '/net/wasabi/data2/nkaijser/PycharmProjects/FirstYearProject/Files/galfit.CONSTRAINTS'

for filter in filters:
    path2 = os.path.join(path, filter)

    for dir in os.listdir(path2):
        path3 = os.path.join(path2, dir)

        shutil.copy(constraint_path, path3)