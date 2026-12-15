class VerticesMapExtractor:
    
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
            
        self._len_map_vertices_indices =\
            len(self._map_vertices_indices)
        
        self._count_mapped = self._len_map_vertices_indices
        
        self._len_next_level_destiny_vertices = \
            self._destiny_next_indices.\
                get_len_next_level_destiny_vertices()
        
        self._next_level_vertices_map = []
        
        for i in range(self._len_next_level_destiny_vertices):
            
            mapped_vertices = set([])
            
            self._next_level_vertices_map.append(mapped_vertices)

    def get_destiny_next_level_vertices_map(self):

        is_debug = False
        
        if is_debug:
            
            print("get_destiny_next_level_vertices_map")
            
        self._copy_last_vertices_map()

        self._get_polygons_vertices_map()
        
        next_level_vertices_map = []

        message = ""

        for i in range(self._len_next_level_destiny_vertices):

            self._get_destiny_next_level_vertex_map(
               i, message, next_level_vertices_map
            )

        return next_level_vertices_map
        
    #

    def _get_destiny_next_level_vertex_map(
        self, index, message, next_level_vertices_map
    ):
        is_debug = False

        if is_debug:
            str_i = str(index)

            message = "\t" + str_i

        vertex_map = []

        vertex_map_set = self._next_level_vertices_map[index]

        for index in vertex_map_set:

            if is_debug:

                str_index = str(index)

                message += "\t" + str_index

            vertex_map.append(index)

        if is_debug:

            print(message)

        next_level_vertices_map.append(vertex_map)
    
    def _copy_last_vertices_map(self):
        
        for i in range(self._len_map_vertices_indices):
            
            origin_indices = self._map_vertices_indices[i]
            
            origin_indices_set = set(origin_indices)
            
            self._next_level_vertices_map[i] = origin_indices_set
    
    def _get_polygons_vertices_map(self):
        
        is_debug = False

        len_mapped_polygons = \
            self._match_obj_data.get_len_mapped_polygons()
        
        if is_debug:
            
            str_len_mapped_polygons = str(len_mapped_polygons)
            
            message = \
                "SubdivisionLevelVerticesMapExtractor:\t" + \
                "_get_polygons_vertices_map:\t" + \
                str_len_mapped_polygons + "\n"
                
            print(message)
            
        # iterate each first level destiny polygon
        
        for i in range(len_mapped_polygons):
            
            mapped_polygon_indices = \
                self._match_obj_data.\
                    get_mapped_polygon_indices(i)
                
            origin_polygon_index =\
                mapped_polygon_indices['index']
            
            is_valid = origin_polygon_index != -1
            
            if is_valid:

                self._get_polygon_vertices_map(
                    i, mapped_polygon_indices,
                    origin_polygon_index
                )

    def _get_polygon_vertices_map(
        self, index, mapped_polygon_indices,
        origin_polygon_index
    ):
        is_debug = False

        vertices_positions_map = mapped_polygon_indices['map']

        if is_debug:

            str_i = str(index)

            str_origin_polygon_index = str(origin_polygon_index)

            message = \
                "\tcurrentLevelPolygon\tdestiny\t" + str_i + \
                "\torigin:\t" + str_origin_polygon_index

            print(message)

        #   get the destiny next subdivision mapped polygons

        destiny_next_level_polygons = \
           self._destiny_next_indices.\
               get_next_level_polygons(index)

        origin_next_level_polygons = \
            self._origin_next_indices.\
                get_next_level_polygons(origin_polygon_index)


        self._get_next_level_polygons_vertices_indices(
            vertices_positions_map,
            destiny_next_level_polygons,
            origin_next_level_polygons
        )
            
    def _get_next_level_polygons_vertices_indices(
        self, vertices_positions_map,
        destiny_next_level_polygons, origin_next_level_polygons
    ):
        is_debug = False
        
        len_vertices_positions_map = len(vertices_positions_map)
                
        for i in range(len_vertices_positions_map):
            
            destiny_next_level_polygon =\
                destiny_next_level_polygons[i]
            
            origin_position = vertices_positions_map[i]
            
            origin_next_level_polygon = \
                origin_next_level_polygons[origin_position]
                
            if is_debug:
                
                str_i = str(i)
                
                str_origin_position = str(origin_position)
                
                message = \
                    "\t\tnext level polygons\tdestiny:\t" +\
                    str_i + "\torigin position:\t" +\
                    str_origin_position
                
                print(message)
            
            self._get_next_level_polygon_vertices_indices(
                vertices_positions_map,
                destiny_next_level_polygon,
                origin_next_level_polygon
            )
                
    def _get_next_level_polygon_vertices_indices(
        self, vertices_positions_map, destiny_polygon,
        origin_polygon
    ):
        len_destiny_polygon = len(destiny_polygon)
            
        for i in range(len_destiny_polygon):

            destiny_vertex_index = destiny_polygon[i]

            origin_position = vertices_positions_map[i]

            origin_vertex_index =\
                origin_polygon[origin_position]

            self._get_next_level_polygon_vertex_indices(
                i, destiny_vertex_index, origin_vertex_index
            )

    def _get_next_level_polygon_vertex_indices(
        self, index, destiny_vertex_index,
        origin_vertex_index
    ):
        is_debug = False

        is_last_level_index = \
            destiny_vertex_index <\
            self._len_map_vertices_indices

        if is_last_level_index:

            self._check_current_mapped_vertex_indices(
                destiny_vertex_index, origin_vertex_index
            )

        if is_debug:

            str_i = str(index)

            str_destiny_vertex_index = str(destiny_vertex_index)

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
    
    def _check_current_mapped_vertex_indices(
        self, destiny_vertex_index, origin_vertex_index
    ):
        is_debug = False
        
        origin_mapped_vertex_indices = \
            self._map_vertices_indices[destiny_vertex_index]

        len_origin_mapped_vertex_indices = \
            len(origin_mapped_vertex_indices)
        
        for i in range(len_origin_mapped_vertex_indices):
            
            origin_mapped_vertex_index =\
                origin_mapped_vertex_indices[i]
            
            is_same_vertex_index = \
                origin_vertex_index == origin_mapped_vertex_index
                
            if is_debug:
                
                str_is_same_vertex_index =\
                    str(is_same_vertex_index)
                
                str_origin_vertex_index =\
                    str(origin_vertex_index)
                
                str_origin_mapped_vertex_index =\
                    str(origin_mapped_vertex_index)
                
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
            
    def _debug_polygons(self, polygons):
        
        len_polygons = len(polygons)
        
        str_len_polygons = str(len_polygons)
        
        message = "_debug_polygons:\t" + str_len_polygons
        
        print(message)
        
        for i in range(len_polygons):
            
            str_i = str(i)
            
            message = "\t" + str_i + "\tpolygon:\t"
            
            polygon = polygons[i]
            
            len_polygon = len(polygon)
            
            for j in range(len_polygon):
                
                vertex_index = polygon[j]
                
                str_vertex_index = str(vertex_index)
                
                message += str_vertex_index + "\t"
                
            print(message)