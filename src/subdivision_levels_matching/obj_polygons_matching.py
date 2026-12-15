class ObjPolygonsMatching:
    
    def __init__(self, polygons_by_vertices):
        
        self._polygons_by_vertices = polygons_by_vertices
    
    def get_polygon_index(self, mapped_vertices_polygon):
        
        len_vertices = len(mapped_vertices_polygon)
        
        possible_polygon = [None] * len_vertices
        
        (polygon_index, polygon_vertices) =  \
            self._search_all_possible_polygons(
                0, len_vertices,
                mapped_vertices_polygon, possible_polygon
            )

        is_valid = polygon_index != -1
        
        if is_valid:
            
            return polygon_index, polygon_vertices
        
        else:
            
            raise Exception("Not found!")
    
    def _search_all_possible_polygons(
        self, current_vertex_index, len_vertices,
        mapped_vertices_polygon, possible_polygon
    ):
        is_not_finished = current_vertex_index < len_vertices
        
        if is_not_finished:
            
            return \
                self._process_current_index(
                    current_vertex_index, len_vertices,
                    mapped_vertices_polygon, possible_polygon        
                )
            
        else:
            
            polygons_intersections =\
                self._get_polygons_indices_intersection(possible_polygon)
                
            len_polygons_intersections = len(polygons_intersections)
            
            is_only_one = len_polygons_intersections == 1
            
            if is_only_one:
                
                polygon_index = polygons_intersections.pop()
                
                return (polygon_index, possible_polygon)
            
            else:
                
                return (-1, None)
        
    def _process_current_index(
        self, current_vertex_index, len_vertices,
        mapped_vertices_polygon, possible_polygon        
    ):
        is_debug = False
        
        polygon_vertices_mapped =\
            mapped_vertices_polygon[current_vertex_index]
            
        len_polygon_vertices_mapped = len(polygon_vertices_mapped)
        
        if is_debug:
            
            str_current_vertex_index = str(current_vertex_index)
            
            str_len_vertices = str(len_vertices)
            
            str_len_polygon_vertices_mapped = \
                str(len_polygon_vertices_mapped)
            
            message =\
                "\titerating:\t" + str_current_vertex_index +\
                "\tof\t" + str_len_vertices + \
                "\tpossibles:\t" + str_len_polygon_vertices_mapped
            
            print(message)
            
        for i in range(len_polygon_vertices_mapped):
            
            vertex_index = polygon_vertices_mapped[i]
            
            possible_polygon[current_vertex_index] = vertex_index
            
            if is_debug:
                
                str_i = str(i)
                
                str_vertex_index =  str(vertex_index)
                
                message = \
                    "\t\tsearch:\t" + str_i + \
                    "\t-\t" + str_vertex_index
                    
                print(message)
        
            next_vertex_index = current_vertex_index + 1
            
            (polygon_index, polygon_vertices) = \
                self._search_all_possible_polygons(
                    next_vertex_index, len_vertices,
                    mapped_vertices_polygon, possible_polygon
                )
                
            # polygon_index = polygon_index_map['index']
            
            is_valid = polygon_index != -1
            
            if is_valid:
                
                return (polygon_index, polygon_vertices)
        
        return (-1, None)
        
    
    def _get_polygons_indices_intersection(self, polygon_vertices_mapped):
        
        is_debug = False
        
        len_polygon_vertices_mapped = len(polygon_vertices_mapped)
        
        if is_debug:
            
            str_len_polygon_vertices_mapped = \
                str(len_polygon_vertices_mapped)
            
            message = \
                "ObjPolygonsMatching:\t_get_polygons_indices_intersection\t" +\
                str_len_polygon_vertices_mapped
                
            print(message)
            
        first_vertex_index = polygon_vertices_mapped[0]
    
        polygons_in_vertex = self._polygons_by_vertices[first_vertex_index]

        for i in range(1, len_polygon_vertices_mapped):
            
            vertex_index = polygon_vertices_mapped[i]
            
            new_polygons_in_vertex = self._polygons_by_vertices[vertex_index]
            
            # self._debug_polygons_in_vertex(new_polygons_in_vertex)
            
            polygons_in_vertex = \
                polygons_in_vertex.intersection(new_polygons_in_vertex)
        
        return polygons_in_vertex
    
    # NOT IN USE YET
    
    
    
    