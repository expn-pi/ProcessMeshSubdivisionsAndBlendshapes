from .paths_manager import PathsManager

import glob

import os

import sys
sys.path.append("..")

from subdivision_levels_matching.obj_data_manager import ObjDataManager

class OBJFilesCompactor:
    
    def __init__(self):
        
        self._paths_manager = PathsManager(is_debug=False)

    def obj_to_cmf(self, file_name):
        
        last_character = file_name[-1]
        
        is_all = last_character == "*"
        
        if is_all:
            
            self._convert_all_obj_files_to_cmf(file_name)
            
        else:

            obj_file_path = \
                self._paths_manager.get_obj_file_path(file_name)
            
            cmf_file_path = \
                self._paths_manager.get_cmf_file_path(file_name)
            
            self._convert_file_obj_to_cmf(
                obj_file_path, cmf_file_path
            )
            
    
    def cmf_to_obj(self, file_name):
        
        last_character = file_name[-1]
        
        is_all = last_character == "*"
        
        if is_all:
            
            
            self._convert_all_cmf_files_to_obj(file_name)
            
        else:
            
            cmf_file_path = \
                self._paths_manager.get_cmf_file_path(file_name)
                
            obj_file_path = \
                self._paths_manager.get_obj_file_path(file_name)

            self._convert_file_cmf_to_obj(
                cmf_file_path, obj_file_path
            )
            
        # file_path = self._paths_manager.get_cmf_file_path(file_name)
        
        # print(file_path)
        
        # obj_data_manager = ObjDataManager()
        
        # obj_data_manager.load_binay(file_path)
        
        # file_path = self._paths_manager.get_obj_file_path(file_name)
        
        # print(file_path)
        
        # obj_data_manager.save(file_path)
    
    def _convert_file_cmf_to_obj(self, cmf_file_path, obj_file_path):

        print(cmf_file_path)

        obj_data_manager = ObjDataManager()

        obj_data_manager.load_binary(cmf_file_path)

        obj_data_manager.save(obj_file_path)

        print(obj_file_path)
        
    def _convert_file_obj_to_cmf(self, obj_file_path, cmf_file_path):

        print(obj_file_path)

        obj_data_manager = ObjDataManager()

        obj_data_manager.load_file(obj_file_path)

        print(cmf_file_path)

        obj_data_manager.save_binary(cmf_file_path)
    
    def _convert_all_obj_files_to_cmf(self, file_name):
        
        is_debug = True
        
        files_folder = file_name[0:-1]
        
        files_folder_path = \
            self._paths_manager.get_files_folder_path(files_folder)
        
        is_folder_exists = os.path.exists(files_folder_path)
        
        if is_folder_exists:
            
            message = "converting files in folder:\t" + files_folder
            
            print(message)
            
            os.chdir(files_folder_path)
            
            search_key = files_folder + "*"
            
            search_path = \
                self._paths_manager.get_obj_file_path(search_key)
                
            print(search_path)
            
            files = glob.glob(search_path)
            
            len_files = len(files)
            
            str_len_files = str(len_files)
            
            for i in range(len_files):
                
                obj_file_path = files[i]
                
                cmf_file_path = \
                    self._get_cmf_file_name_by_obj_path(obj_file_path)
                
                if is_debug:
                    
                    str_i = str(i)
                    
                    message =\
                        "\t" + str_i + "\tof\t" + str_len_files + "\n" + \
                        "\t\tconverting\ttobj:\t" + obj_file_path + "\n" + \
                        "\t\tto\tcmf:\t" + cmf_file_path
                        
                    print(message)
                    
                    self._convert_file_obj_to_cmf(
                        obj_file_path, cmf_file_path
                    )
        
        else:
            
            message = "File Folder Path not found:\t" + files_folder_path
            
            raise Exception(message)
            
    def _convert_all_cmf_files_to_obj(self, file_name):
        
        is_debug = True
        
        files_folder = file_name[0:-1]
        
        files_folder_path = \
            self._paths_manager.get_files_folder_path(files_folder)
        
        print("Enter in right one?")
        
        is_folder_exists = os.path.exists(files_folder_path)
        
        if is_folder_exists:
            
            message = "converting files in folder:\t" + files_folder
            
            print(message)
            
            os.chdir(files_folder_path)
            
            search_key = files_folder + "*"
            
            search_path = \
                self._paths_manager.get_cmf_file_path(search_key)
                
            print(search_path)
            
            files = glob.glob(search_path)
            
            len_files = len(files)
            
            str_len_files = str(len_files)
            
            for i in range(len_files):
                
                cmf_file_path = files[i]
                
                obj_file_path = \
                    self._get_obj_file_name_by_cmf_path(cmf_file_path)
                
                if is_debug:
                    
                    str_i = str(i)
                    
                    message =\
                        "\t" + str_i + "\tof\t" + str_len_files + "\n" + \
                        "\t\tconverting\tcmf:\t" + cmf_file_path + "\n" + \
                        "\t\tto\tobj:\t" + obj_file_path
                        
                    print(message)
                    
                    self._convert_file_cmf_to_obj(
                        cmf_file_path, obj_file_path
                    )
        
        else:
            
            message = "File Folder Path not found:\t" + files_folder_path
            
            raise Exception(message)
    
    def _convert_obj_files_to_cmf(self, file_name):
        
        is_debug = True
        
        files_folder = file_name[0:-1]
        
        files_folder_path = \
            self._paths_manager.get_files_folder_path(files_folder)
        
        is_folder_exists = os.path.exists(files_folder_path)
        
        if is_folder_exists:
            
            message = "converting files in folder:\t" + files_folder
            
            print(message)
            
            os.chdir(files_folder_path)
            
            search_key = files_folder + "*"
            
            search_path = \
                self._paths_manager.get_cmf_file_path(search_key)
                
            print(search_path)
            
            files = glob.glob(search_path)
            
            len_files = len(files)
            
            str_len_files = str(len_files)
            
            for i in range(len_files):
                
                cmf_file_path = files[i]
                
                obj_file_path = \
                    self._get_obj_file_name_by_cmf_path(cmf_file_path)
                
                if is_debug:
                    
                    str_i = str(i)
                    
                    message =\
                        "\t" + str_i + "\tof\t" + str_len_files + "\n" + \
                        "\t\tconverting\ttobj:\t" + obj_file_path + "\n" + \
                        "\t\tto\tcmf:\t" + cmf_file_path
                        
                    print(message)
                    
                    self._convert_file_cmf_to_obj(
                        cmf_file_path, obj_file_path
                    )
        
        else:
            
            message = "File Folder Path not found:\t" + files_folder_path
            
            raise Exception(message)
    
    def _get_cmf_file_name_by_obj_path(self, obj_file_path):
        
        base_file_path = obj_file_path[0:-3]
        
        return base_file_path + "cmf"
    
    def _get_obj_file_name_by_cmf_path(self, obj_file_path):
        
        base_file_path = obj_file_path[0:-3]
        
        return base_file_path + "obj"
        
        
    
