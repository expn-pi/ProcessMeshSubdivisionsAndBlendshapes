from subdivision_levels_matching.obj_data_manager import ObjDataManager

class ProjectSubmeshToNextSubdivision:
    
    def __init__(self, vertices_map, destiny_indices):
        
        self._vertices_map = vertices_map
        
        self._destiny_poligons = \
            destiny_indices.get_all_next_level_poligons()

    def get_projected_origin_data(
        self, origin_obj_data
    ):
        destiny_vertices = \
            self._get_destiny_vertices(origin_obj_data)
 
        destiny_obj_data = ObjDataManager()
        
        destiny_obj_data.\
            set_external_data(
                destiny_vertices, self._destiny_poligons
            )
            
        return destiny_obj_data

    def _get_destiny_vertices(self, origin_obj_data):
        
        is_debug = False
        
        len_vertices_map = len(self._vertices_map)
        
        origin_vertices = origin_obj_data.get_vertices()
        
        destiny_vertices = []
        
        if is_debug:
            
            str_len_vertices_map = str(len_vertices_map)
            
            message =\
                "ProjectSubmeshToNextSubdivision:\t" +\
                "_get_destiny_vertices:\t" + str_len_vertices_map
                
            print(message)

        for i in range(len_vertices_map):
            
            origin_vertex_indices = self._vertices_map[i]
            
            if is_debug:
                
                str_i = str(i)
                
                message = "\t" + str_i + "\t-"
                
                for origin_index in origin_vertex_indices:
                    
                    str_origin_index = str(origin_index)
                    
                    message += "\t" + str_origin_index
                    
                print(message)
            
            vertex = None
            
            len_origin_vertex_indices =\
                len(origin_vertex_indices)
            
            is_one = len_origin_vertex_indices == 1
            
            if is_one:
                
                origin_vertex_index_0 = origin_vertex_indices[0]
                
                vertex = origin_vertices[origin_vertex_index_0]
            
            else:
                
                vertex_sum = \
                    self._get_vertices_sum(
                        len_origin_vertex_indices,
                        origin_vertex_indices, origin_vertices
                    )
                
                vertex = \
                    self._divide_vertex_sum(
                        len_origin_vertex_indices, vertex_sum
                    )
                
                if is_debug:

                    str_vertex_sum =\
                        self._get_debug_vertex(vertex_sum)
                    
                    str_vertex = self._get_debug_vertex(vertex)
                    
                    message = \
                        "ProjectSubmeshToNextSubdivision\t" + \
                        "_get_destiny_vertices:\t" + \
                        "\t(\t" + str_vertex_sum + "\t)" + \
                        "\t(\t" + str_vertex + "\t)"
                        
                    print(message)
                
            destiny_vertices.append(vertex)
        
        return destiny_vertices
    
    def _get_vertices_sum(
        self, len_origin_vertex_indices,
        origin_vertex_indices, origin_vertices
    ):
        is_debug = False

        vertex_sum = [0.0, 0.0, 0.0]
        
        if is_debug:
            
            str_len_origin_vertex_indices =\
                str(len_origin_vertex_indices)
            
            str_vertex_sum = self._get_debug_vertex(vertex_sum)
            
            message = \
                "ProjectSubmeshToNextSubdivision\t" + \
                "_get_vertices_sum:\t" + \
                str_len_origin_vertex_indices + \
                "\t(\t" + str_vertex_sum + "\t)"
                
            print(message)
            
        for i in range(len_origin_vertex_indices):
                
            origin_vertex_index = origin_vertex_indices[i]
            
            vertex = origin_vertices[origin_vertex_index]
                
            for j in range(3):
                
                coordinate_sum = vertex_sum[j]
                
                coordinate = vertex[j]
                
                coordinate_sum += coordinate
                
                vertex_sum[j] = coordinate_sum
            
            if is_debug:

                str_i = str(i)
                
                str_vertex_sum =\
                    self._get_debug_vertex(vertex_sum)
                
                message = \
                    "_get_vertices_sum:\t" + str_i + "\t" + \
                    "\t(\t" + str_vertex_sum + "\t)"
                    
                print(message)
        
        return vertex_sum
    
    def _divide_vertex_sum(
        self, len_origin_vertex_indices, vertex_sum
    ):
        
        average_vertex = []
        
        for i in range(3):
            
            coordinate_sum = vertex_sum[i]
            
            coordinate =\
                coordinate_sum / len_origin_vertex_indices
            
            average_vertex.append(coordinate)    
            
        return average_vertex

    def _get_debug_vertex(self, vertex):
        
        debug_vertex = ""
        
        for i in range(3):
            
            coordinate = vertex[i]
            
            str_coordinate = str(coordinate)
            
            debug_vertex += "\t" + str_coordinate
        
        return debug_vertex
    