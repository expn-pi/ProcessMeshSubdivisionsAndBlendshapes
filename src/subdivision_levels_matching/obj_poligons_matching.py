class ObjPoligonsMatching:
    
    def __init__(self, poligons_by_vertices):
        
        self._poligons_by_vertices = poligons_by_vertices
    
    def get_poligon_index(self, mapped_vertices_poligon):
        
        len_vertices = len(mapped_vertices_poligon)
        
        possible_poligon = [None] * len_vertices
        
        (poligon_index, poligon_vertices) =  \
            self._search_all_possibles_poligons(
                0, len_vertices, mapped_vertices_poligon, possible_poligon
            )

        is_valid = poligon_index != -1
        
        if is_valid:
            
            return poligon_index, poligon_vertices
        
        else:
            
            raise Exception("Not founded!")
    
    def _search_all_possibles_poligons(
        self, actual_vertex_index, len_vertices,
        mapped_vertices_poligon, possible_poligon
    ):
        is_not_finished = actual_vertex_index < len_vertices
        
        if is_not_finished:
            
            return \
                self._process_actual_index(
                    actual_vertex_index, len_vertices,
                    mapped_vertices_poligon, possible_poligon        
                )
            
        else:
            
            poligons_intersections =\
                self._get_poligons_indices_intersection(possible_poligon)
                
            len_poligons_intersections = len(poligons_intersections)
            
            is_only_one = len_poligons_intersections == 1
            
            if is_only_one:
                
                poligon_index = poligons_intersections.pop()
                
                return (poligon_index, possible_poligon)
            
            else:
                
                return (-1, None)
        
    def _process_actual_index(
        self, actual_vertex_index, len_vertices,
        mapped_vertices_poligon, possible_poligon        
    ):
        is_debug = False
        
        poligon_vertices_mapped =\
            mapped_vertices_poligon[actual_vertex_index]
            
        len_poligon_vertices_mapped = len(poligon_vertices_mapped)
        
        if is_debug:
            
            str_actual_vertex_index = str(actual_vertex_index)
            
            str_len_vertices = str(len_vertices)
            
            str_len_poligon_vertices_mapped = \
                str(len_poligon_vertices_mapped)
            
            message =\
                "\titerating:\t" + str_actual_vertex_index +\
                "\tof\t" + str_len_vertices + \
                "\tpossibles:\t" + str_len_poligon_vertices_mapped
            
            print(message)
            
        for i in range(len_poligon_vertices_mapped):
            
            vertex_index = poligon_vertices_mapped[i]
            
            possible_poligon[actual_vertex_index] = vertex_index
            
            if is_debug:
                
                str_i = str(i)
                
                str_vertex_index =  str(vertex_index)
                
                message = \
                    "\t\tsearch:\t" + str_i + \
                    "\t-\t" + str_vertex_index
                    
                print(message)
        
            next_vertex_index = actual_vertex_index + 1
            
            (poligon_index, poligon_vertices) = \
                self._search_all_possibles_poligons(
                    next_vertex_index, len_vertices,
                    mapped_vertices_poligon, possible_poligon
                )
                
            # poligon_index = poligon_index_map['index']
            
            is_valid = poligon_index != -1
            
            if is_valid:
                
                return (poligon_index, poligon_vertices)
        
        return (-1, None)
        
    
    def _get_poligons_indices_intersection(self, poligon_vertices_mapped):
        
        is_debug = False
        
        len_poligon_vertices_mapped = len(poligon_vertices_mapped)
        
        if is_debug:
            
            str_len_poligon_vertices_mapped = \
                str(len_poligon_vertices_mapped)
            
            message = \
                "ObjPoligonsMatching:\t_get_poligons_indices_intersection\t" +\
                str_len_poligon_vertices_mapped
                
            print(message)
            
        first_vertex_index = poligon_vertices_mapped[0]
    
        poligons_in_vertex = self._poligons_by_vertices[first_vertex_index]

        for i in range(1, len_poligon_vertices_mapped):
            
            vertex_index = poligon_vertices_mapped[i]
            
            new_poligons_in_vertex = self._poligons_by_vertices[vertex_index]
            
            # self._debug_poligons_in_vertex(new_poligons_in_vertex)
            
            poligons_in_vertex = \
                poligons_in_vertex.intersection(new_poligons_in_vertex)
        
        return poligons_in_vertex
    
    # NOT IN USE YEAT
    
    
    
    