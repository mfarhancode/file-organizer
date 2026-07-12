from pathlib import Path
import shutil
from datetime import datetime
from tkinter.filedialog import askdirectory
import sys

print('Choose the folder which have unorganized files:')
p = askdirectory(mustexist=True)
pth = Path(rf'{p}')
print('This folder is chosen:')
print(p)

all_files_and_dirs = list(pth.rglob('*'))

all_files = []
all_files_ext = []
for f in all_files_and_dirs:
    if f.is_file() and f.suffix:
        # print(f.name)
        all_files.append(f)
        all_files_ext.append(f.suffix)

print('Total files found:', len(all_files))
procceed = input("Do you want to procceed? (y/n)").lower().strip()
if procceed not in ['y', 'yes']:
    sys.exit()

print('''
1:Copy and paste files in new organized folder (recommended)
2:Move all files to new organized folder 
''')

while True:
    option = input('Choose one option(1/2):').strip()
    if option in ['1', '2']:
        break


# make new folder - main
ct = datetime.now().strftime("%Y-%m-%d %H.%M.%S")
new_dir = pth.parent / f'{pth.name} - Organized - {ct}'
print(new_dir)
print(type(new_dir))
new_dir.mkdir(exist_ok=True)
# make_target_folder()

# make new sub folders
for ext in list(set(all_files_ext)):
    new_dir_name =  new_dir / ext[1:]
    # print(new_dir_name)
    new_dir_name.mkdir(exist_ok=True)


def rename_if_file_exists(file_path, num=0):
    file_path = Path(file_path)

    if file_path.exists():
        num += 1
        file_stem = file_path.stem
        file_suffix = file_path.suffix
        parent = file_path.parent
        suffix_to_remove = f' ({num-1})' # in case the file with same name + (n) already exists
        if file_stem.endswith(suffix_to_remove):
            file_stem = file_stem[:-len(suffix_to_remove)]
        new_file_path =  parent / (f'{file_stem} ({num}){file_suffix}')
        return rename_if_file_exists(new_file_path, num=num)
    else:
        return file_path
        
if option == '1':
    for file in all_files:
        orgnl_flpth = str(file)
        # print('Original path',orgnl_flpth)
        trgt_flpth = str(file.parent / new_dir / file.suffix[1:] / file.name)
        trgt_flpth = rename_if_file_exists(trgt_flpth)
        # print('Final path',trgt_flpth)
        # print()
        shutil.copy2(orgnl_flpth, trgt_flpth)
elif option == '2':
    for file in all_files:
        orgnl_flpth = str(file)
        # print('Original path',orgnl_flpth)
        trgt_flpth = str(file.parent / new_dir / file.suffix[1:] / file.name)
        trgt_flpth = rename_if_file_exists(trgt_flpth)
        shutil.move(orgnl_flpth, trgt_flpth)

print(f'Files have been organized into new folder:{new_dir.name}.')
