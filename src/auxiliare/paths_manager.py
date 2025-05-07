import os

class PathsManager:
    
    def __init__(self, is_debug=False):
        
        actual_folder = os.path.dirname(__file__)
        
        self._src_folder = os.path.dirname(actual_folder)
        
        self._project_root = os.path.dirname(self._src_folder)
        
        self._files_path = self._project_root + "\\files\\"
        
        self._obj_extension = ".obj"
        
        self._cmf_extension = ".cmf"
        
        if is_debug:
            
            message = \
                "PathsManager:\n" + \
                "\troot:\t" + self._project_root + "\n" + \
                "\tsrc:\t" + self._src_folder
                
            print(message)

    def get_obj_file_path(self, file_name):
        
        return self._files_path + file_name + self._obj_extension
    
    def get_cmf_file_path(self, file_name):
        
        return self._files_path + file_name + self._cmf_extension
    
    def get_files_folder_path(self, folder):
        
        return self._files_path + "\\" + folder + "\\"