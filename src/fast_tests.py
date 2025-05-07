import os

from subdivision_levels_matching.obj_data_manager import ObjDataManager

# basic to fast load obj files

src_folder = os.path.dirname(__file__)

project_root = os.path.dirname(src_folder)

files_path = project_root + "\\files\\"

extension = ".obj"

def get_obj_file_path(file_name):
    
    return files_path + file_name + extension


# load obj files

obj_path = get_obj_file_path("ToWeld_SD_03")

obj_data_manager = ObjDataManager()

obj_data_manager.load_file(obj_path)

print(obj_path)

obj_path = get_obj_file_path("Welded_SD_03")

obj_data_manager = ObjDataManager()

obj_data_manager.load_file(obj_path)

print(obj_path)

