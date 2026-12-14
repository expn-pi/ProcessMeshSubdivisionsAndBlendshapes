from auxiliary.paths_manager import PathsManager
from transform.obj_vertices_transformer import ObjVerticesTransformer

import os
import glob

class ObjFilesTransformer:
    
    def __init__(self, scale, y_rotation, offset):
        
        self._paths_manager = PathsManager(is_debug=False)
        
        self._vertices_transformer = \
            ObjVerticesTransformer(scale, y_rotation, offset)
        
        self._output_folder = "Transformed/"
    
    def transform(self, file_name):
        
        last_character = file_name[-1]
        
        is_all = last_character == "*"
        
        if is_all:
            
            self._transform_all_files(file_name)
        
        else:
            
            path = self._paths_manager.get_obj_file_path(file_name)
            
            folder_path = os.path.dirname(path)
            
            self._create_missing_folder(folder_path)
            
            self._transform_file(path)
    
    # private
    
    def _transform_all_files(self, file_name):
        
        folder = file_name[0:-1]
        
        folder_path = self._paths_manager.get_files_folder_path(folder)
        
        self._create_missing_folder(folder_path)
        
        search_path = self._paths_manager.get_obj_file_path(file_name)
        
        paths = glob.glob(search_path)
        
        for path in paths:
            
            self._transform_file(path)
    
    def _create_missing_folder(self, folder_path):
        
        is_folder_exists = os.path.exists(folder_path)
        
        is_folder_missing = not is_folder_exists
        
        if is_folder_missing:
            
            os.makedirs(folder_path)
            
            message = "Input folder created, empty:\t" + folder_path
            
            raise Exception(message)
    
    def _transform_file(self, path):
        
        folder_path = os.path.dirname(path)
        
        output_folder_path = folder_path + "/" + self._output_folder
        
        os.makedirs(output_folder_path, exist_ok=True)
        
        file_name = os.path.basename(path)
        
        output_path = output_folder_path + file_name
        
        print(path)
        
        self._vertices_transformer.transform(path)
        
        self._vertices_transformer.save(output_path)
        
        print(output_path)
