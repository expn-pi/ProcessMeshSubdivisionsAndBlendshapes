class SubdivisionLevelVerticesMapExtractor:
    
    def __init__(
            self, origin_next_indices, destiny_next_indices, 
            match_obj_data
        ):

        self._destiny_next_indices = destiny_next_indices
        
        self._origin_next_indices = origin_next_indices
        
        self._match_obj_data = match_obj_data
        
        # vertices map
        
        self._map_vertices_indices = \
            match_obj_data.get_map_vertices_indices()
            
        self._len_map_vertices_indices = len(self._map_vertices_indices)
        
        self._count_mapped = self._len_map_vertices_indices
        
        self._len_next_level_destiny_vertices = \
            self._destiny_next_indices.get_len_next_level_destiny_vertices()
        
        self._next_level_vertices_map = []
        
        for i in range(self._len_next_level_destiny_vertices):
            
            mapped_vertices = set([])
            
            self._next_level_vertices_map.append(mapped_vertices)

    def get_destiny_next_level_vertices_map(self):
        
        is_debug = False
        
        if is_debug:
            
            print("get_destiny_next_level_vertices_map")
            
        self._copy_last_vertices_map()

        self._get_poligons_vertices_map()
        
        next_level_vertices_map = []
        
        for i in range(self._len_next_level_destiny_vertices):
            
            if is_debug:
                
                str_i = str(i)
                
                message = "\t" + str_i
                
            vertex_map = []
            
            vertex_map_set = self._next_level_vertices_map[i]

            for index in vertex_map_set:
                
                if is_debug:
                    
                    str_index = str(index)
                    
                    message += "\t" + str_index
                    
                vertex_map.append(index)
            
            if is_debug:
                
                print(message)
                
            next_level_vertices_map.append(vertex_map)

        return next_level_vertices_map
        
    #
    
    def _copy_last_vertices_map(self):
        
        for i in range(self._len_map_vertices_indices):
            
            origin_indices = self._map_vertices_indices[i]
            
            origin_indices_set = set(origin_indices)
            
            self._next_level_vertices_map[i] = origin_indices_set
    
    def _get_poligons_vertices_map(self):
        
        is_debug = False
        is_details = False

        len_mapped_poligons = \
            self._match_obj_data.get_len_mapped_poligons()
        
        if is_debug:
            
            str_len_mapped_poligons = str(len_mapped_poligons)
            
            message = \
                "SubdivisionLevelVerticesMapExtractor:\t" + \
                "_get_poligons_vertices_map:\t" + \
                str_len_mapped_poligons + "\n"
                
            print(message)
            
        # iterate each first level destiny poligon
        
        for i in range(len_mapped_poligons):
            
            mapped_poligon_indices = \
                self._match_obj_data.get_mapped_poligon_indices(i)
                
            origin_poligon_index = mapped_poligon_indices['index']
            
            is_valid = origin_poligon_index != -1
            
            if is_valid:
            
                vertices_positions_map = mapped_poligon_indices['map']
                
                if is_details:
                    
                    str_i = str(i)
                    
                    str_origin_poligon_index = str(origin_poligon_index)
                    
                    message = \
                        "\tactualLevelPoligon\tdestiny\t" + str_i + \
                        "\torigin:\t" + str_origin_poligon_index
                    
                    print(message)
                
                #   get the destiny next subdivision mapped poligons
                
                destiny_next_level_poligons = \
                   self._destiny_next_indices.get_next_level_poligons(i)
                
                origin_next_level_poligons = \
                    self._origin_next_indices.\
                        get_next_level_poligons(origin_poligon_index)
                
                
                self._get_next_level_poligons_vertices_indices(
                    vertices_positions_map,
                    destiny_next_level_poligons, origin_next_level_poligons
                );
            
    def _get_next_level_poligons_vertices_indices(
        self, vertices_positions_map,
        destiny_next_level_poligons, origin_next_level_poligons
    ):
        is_debug = False
        
        len_vertices_positions_map = len(vertices_positions_map)
                
        for i in range(len_vertices_positions_map):
            
            destiny_next_level_poligon = destiny_next_level_poligons[i]
            
            origin_position = vertices_positions_map[i]
            
            origin_next_level_poligon = \
                origin_next_level_poligons[origin_position]
                
            if is_debug:
                
                str_i = str(i)
                
                str_origin_position = str(origin_position)
                
                message = \
                    "\t\tnext level poligons\tdestiny:\t" + str_i + \
                    "\torigin position:\t" + str_origin_position
                
                print(message)
            
            self._get_next_level_poligon_vertices_indices(
                vertices_positions_map,
                destiny_next_level_poligon, origin_next_level_poligon
            )
                
    def _get_next_level_poligon_vertices_indices(
        self, vertices_positions_map, destiny_poligon, origin_poligon
    ):
        is_debug = False
        
        len_destiny_poligon = len(destiny_poligon)
            
        for i in range(len_destiny_poligon):
            
            destiny_vertex_index = destiny_poligon[i]
            
            origin_position = vertices_positions_map[i]
            
            origin_vertex_index = origin_poligon[origin_position]
            
            is_last_level_index = \
                destiny_vertex_index < self._len_map_vertices_indices

            if is_last_level_index:
                
                self._check_actual_subdivision_mapped_vertex_indices(
                    destiny_vertex_index, origin_vertex_index
                )

            if is_debug:
                
                str_i = str(i)
                
                str_destiny_vertex_index =  str(destiny_vertex_index)
                
                str_origin_vertex_index = str(origin_vertex_index)
                
                str_is_last_level_index = str(is_last_level_index)
                
                message = \
                    "\t\t\tvertex:\t" + str_i + \
                    "\tdestiny:\t" + str_destiny_vertex_index + \
                    "\torigin:\t" + str_origin_vertex_index + \
                    "\tis_last_level:\t" + str_is_last_level_index
                
                print(message)
            
            origin_vertices_indices_set = \
                self._next_level_vertices_map[destiny_vertex_index]
            
            origin_vertices_indices_set.add(origin_vertex_index)
    
    def _check_actual_subdivision_mapped_vertex_indices(
        self, destiny_vertex_index, origin_vertex_index
    ):
        is_debug = False
        
        origin_mapped_vertex_indices = \
            self._map_vertices_indices[destiny_vertex_index]

        len_origin_mapped_vertex_indices = \
            len(origin_mapped_vertex_indices)
        
        for i in range(len_origin_mapped_vertex_indices):
            
            origin_mapped_vertex_index = origin_mapped_vertex_indices[i]
            
            is_same_vertex_index = \
                origin_vertex_index == origin_mapped_vertex_index
                
            if is_debug:
                
                str_is_same_vertex_index = str(is_same_vertex_index)
                
                str_origin_vertex_index = str(origin_vertex_index)
                
                str_origin_mapped_vertex_index = str(origin_mapped_vertex_index)
                
                message = \
                    "\t\t\t\tis_mapped_correct:\t" + \
                    str_is_same_vertex_index + \
                    "\toriginal:\t" + str_origin_vertex_index + \
                    "\tMapped:\t" + str_origin_mapped_vertex_index
                    
                    
                print(message)
               
            if is_same_vertex_index:
                
                return

        raise Exception("Wrong last vertex index mapped!")
    
    #
            
    def _debug_poligons(self, poligons):
        
        len_poligons = len(poligons)
        
        str_len_poligons = str(len_poligons)
        
        message = "_debug_poligons:\t" + str_len_poligons
        
        print(message)
        
        for i in range(len_poligons):
            
            str_i = str(i)
            
            message = "\t" + str_i + "\tpoligon:\t"
            
            poligon = poligons[i]
            
            len_poligon = len(poligon)
            
            for j in range(len_poligon):
                
                vertex_index = poligon[j]
                
                str_vertex_index = str(vertex_index)
                
                message += str_vertex_index + "\t"
                
            print(message)