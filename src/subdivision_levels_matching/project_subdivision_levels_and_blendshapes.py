from match_3d_data.match_obj_data\
    import MatchObjData

from subdivision_levels_matching.obj_data_manager\
    import ObjDataManager

from subdivision_levels_matching.\
    next_subdivision_level_indices_generator\
        import NextSubdivisionLevelIndicesGenerator
    
from subdivision_levels_matching.\
    project_submesh_to_next_subdivision\
        import ProjectSubmeshToNextSubdivision
    
from subdivision_levels_matching.\
    subdivision_level_vertices_map_extractor\
        import SubdivisionLevelVerticesMapExtractor

import math
    
import glob

import os
    
class ProjectSubdivisionLevelsAndBlendshapes:
    
    def __init__(self, project_root, blend_shapes_folder=None):
        
        self._files_path = project_root + "/files/"
        
        self._blend_shapes_folder = None
        
        is_not_none = blend_shapes_folder is not None
            
        if is_not_none:
            
            self._blend_shapes_folder = \
                self._files_path + blend_shapes_folder + "/"
        
        self._extension = ".obj"
        
        self._levels = None
        
        self._obj_first_level = None
        
        self._obj_last_level = None
        
        #
        
        self._match_obj_data = None
        
        self._obj_origin_current_level = None
        self._obj_destiny_current_level = None
        
        self._origin_next_indices = None
        self._destiny_next_indices = None
    
    def set_origin_subdivisions_files(
        self, file_name_0, file_name_1
    ):
        obj_0 = self._load_obj(file_name_0)
        
        obj_1 = self._load_obj(file_name_1)
        
        (obj_first_level, obj_last_level) =\
            self._get_sorted_obj(obj_0, obj_1)
            
        len_first_level = obj_first_level.get_len_polygons()
        
        len_last_level = obj_last_level.get_len_polygons()
        
        self._levels = \
            self._get_subdivision_levels(
                len_first_level, len_last_level
            )
            
        is_valid = self._levels is not None
        
        if is_valid:
            
            self._obj_first_level = obj_first_level
            
            self._obj_last_level = obj_last_level
        
        else:
            
            message = "The polygons files size does not match!"
            
            print(message)

    def run(
        self, input_file_name, output_file_name, is_to_weld=False
    ):
        is_levels_valid = self._levels is not None
        
        if is_levels_valid:
            
            obj_destiny_first_level =\
                self._load_obj(input_file_name)
            
            project =\
                self._run(
                    obj_destiny_first_level, is_to_weld=is_to_weld
                )

            obj_destiny_last_level = \
                project.\
                    get_projected_origin_data(self._obj_last_level)
            
            path = self._get_obj_file_path(output_file_name)
            
            obj_destiny_last_level.save(path)
            
            is_blend_shapes = self._blend_shapes_folder is not None
            
            if is_blend_shapes:
                
                self._write_blendshapes(project)
        
        else:
            
            message =\
                "You need to assign valid subdivision files first!"
            
            print(message)
    
    # private
    
    #       set origin subdivision files
    
    def _get_sorted_obj(self, obj_0, obj_1):
        
        len_0 = obj_0.get_len_polygons()
        
        len_1 = obj_1.get_len_polygons()
        
        is_sorted = len_0 < len_1
        
        if is_sorted:
            
            return (obj_0, obj_1)
        
        else:
            
            return (obj_1, obj_0)
    
    def _get_subdivision_levels(
        self, len_first_level, len_last_level
    ):
        is_debug = True
        
        proportion = len_last_level / len_first_level
        
        mod = proportion % 1.0
        
        is_integer = mod == 0
        
        if is_integer:
            
            f_levels = math.log(proportion, 4)
            
            mod = f_levels % 1.0
            
            is_integer = mod == 0
            
            if is_integer:
            
                levels = int(f_levels)
                
                if is_debug:
                    
                    str_len_first_level = str(len_first_level)
                    
                    str_len_last_level = str(len_last_level)
                    
                    str_proportion = str(proportion)
                    
                    str_levels = str(levels)
                    
                    message = \
                        "_get_subdivision_levels:\t" + \
                        "\tfirst size:\t" + str_len_first_level + \
                        "\tlast size:\t" + str_len_last_level + \
                        "\tproportion:\t" + str_proportion + \
                        "\tlevels:\t" + str_levels
                        
                    print(message)
                
                return levels
            
            else:
                return None
        
        else:
            return None

    #       run
    
    def _run(
        self, obj_destiny_first_level, is_to_weld=False
    ):
        
        is_debug = True

        self._obj_origin_current_level = self._obj_first_level
        
        self._obj_destiny_current_level = obj_destiny_first_level
        
        self._match_obj_data = MatchObjData(is_to_weld)
        
        self._match_obj_data.\
            map_data(
                self._obj_origin_current_level,
                self._obj_destiny_current_level
            )
        
        last_level_index = self._levels -1
        
        # match_obj_data
        # obj_origin_current_level, obj_destiny_current_level,
        # origin_next_indices, destiny_next_indices
        
        for i in range(self._levels):
            
            if is_debug:
                
                level = i + 1
                
                str_level = str(level)
                
                message = "subdivision level:\t" + str_level
                
                print(message)
            
            is_not_last_level = i < last_level_index

            project = \
                self._process_next_level(is_not_last_level)
            
            is_not_none = project is not None
            
            if is_not_none:
                
                return project
                
        return None
            
    
    def _process_next_level(
        self, is_not_last_level
    ):
        # get the next level polygons and vertices indices
        
        #   do it for origin file
        self._origin_next_indices =\
            NextSubdivisionLevelIndicesGenerator(
                self._obj_origin_current_level
            )

        #   do it for destiny file
        self._destiny_next_indices =\
            NextSubdivisionLevelIndicesGenerator(
                self._obj_destiny_current_level
            )
        
        #   get vertices map
        
        vertices_map_extractor =\
            SubdivisionLevelVerticesMapExtractor(
                self._origin_next_indices,
                self._destiny_next_indices,
                self._match_obj_data
            )
        
        next_level_vertices_map = \
            vertices_map_extractor.\
                get_destiny_next_level_vertices_map()

        # Prepare for next iteration

        if is_not_last_level:
            
            #   get fake obj data manager,
            #       to be used in next iteration
            
            self._obj_origin_current_level =\
                self._origin_next_indices.get_next_level_data()
            
            self._obj_destiny_current_level =\
                self._destiny_next_indices.get_next_level_data()
            
            #   update the matching for next subdivision level
            
            self._match_obj_data = MatchObjData()
            
            self._match_obj_data.\
                map_by_last_level_data(
                    next_level_vertices_map,
                    self._obj_origin_current_level,
                    self._obj_destiny_current_level
                )
        else:
            
            # return result
            
            return \
                ProjectSubmeshToNextSubdivision(
                    next_level_vertices_map,
                    self._destiny_next_indices
                )
        
    def _write_blendshapes(self, project):
        
        is_debug = True
        
        is_folder_exists =\
            os.path.exists(self._blend_shapes_folder)
        
        if is_folder_exists:
            
            origin_path = self._blend_shapes_folder + "Origin/"
            
            destiny_path = self._blend_shapes_folder + "Destiny/"
            
            os.makedirs(destiny_path, exist_ok=True)
            
            if is_debug:
                
                print(origin_path)
            
            os.chdir(origin_path)
            
            search_key = "*" + self._extension
            
            files = glob.glob(search_key)
            
            len_files = len(files)
            
            for i in range(len_files):
                
                file = files[i]
                
                if is_debug:
                    
                    print(file)
                    
                origin_file_path = origin_path + file
                    
                obj_origin_data = ObjDataManager()
                
                obj_origin_data.load_file(origin_file_path)
                
                obj_destiny_data = \
                    project.\
                        get_projected_origin_data(obj_origin_data)
                
                destiny_file_path = destiny_path + file
                
                obj_destiny_data.save(destiny_file_path)
        
    #       auxiliary
    
    def _load_obj(self, file_name):
        
        path = self._get_obj_file_path(file_name)
        
        obj_data = ObjDataManager()
        
        obj_data.load_file(path)
        
        return obj_data
    
    def _get_obj_file_path(self, file_name):
        
        return self._files_path + file_name + self._extension