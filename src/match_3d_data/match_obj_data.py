from scipy.spatial import KDTree

from subdivision_levels_matching.obj_poligons_matching \
    import ObjPoligonsMatching


class MatchObjData:
    
    def __init__(self, is_to_weld=False):
        
        self._query_radius = 0.0001
        
        # destiny to origin
        
        self._len_destiny = 0;
        
        # self._map_vertices_indices = None
        
        # self._vertices_distances = None
        
        self._mapped_poligons_indices = []
        
        self._len_mapped_poligons_indices = 0
        
        # weld data
        
        self._is_to_weld = is_to_weld
        
        self._all_vertices_indices_map =  None
        
    def map_data(
        self, origin_obj, destiny_obj
    ):
        is_debug = False
        
        # map vertices
        
        #   destiny to origin

        #remove this?
        # (indices, distances) =\
        #   self._map_vertices(origin_obj, destiny_obj)
        
        #self._map_vertices_indices = indices
        
        #self._vertices_distances = distances
        
        #self._len_destiny = len(self._map_vertices_indices)
        
        self._map_vertices_and_duplicates(
            origin_obj, destiny_obj
        )

        self._len_destiny = len(self._all_vertices_indices_map)
        
        if is_debug:
            
            str_is_to_weld = str(self._is_to_weld)
            
            message = \
                "MatchObjData:\tmap_data:\tis_to_weld:\t" +\
                str_is_to_weld
            
            print(message)
            
            # self._debug_map_vertices(indices, distances)

        self._map_poligons(origin_obj, destiny_obj)

    def map_by_last_level_data(
        self, all_vertices_indices_map,
        origin_last_level_data, destiny_last_level_data
    ):
        is_debug = False
        
        self._len_destiny = len(all_vertices_indices_map)
        
        # self._map_vertices_indices = last_level_map
        
        self._all_vertices_indices_map = all_vertices_indices_map
        
        if is_debug:
            
            str_len_last_level_map = str(self._len_destiny)
            
            message = \
                "MatchObjData:\tmap_by_last_level_data:\t" + \
                "last_level_map:\t" + str_len_last_level_map
                
            print(message)
        
        self._map_poligons(
            origin_last_level_data, destiny_last_level_data
        )
    
    def get_map_vertices_indices(self):
        
        return self._all_vertices_indices_map
    
    def get_len_mapped_poligons(self):
        
        return self._len_mapped_poligons_indices;
    
    def get_mapped_poligon_indices(
        self, poligon_index
    ):
        return self._mapped_poligons_indices[poligon_index]
    
    # mapping actual level
    
    #   mapping vertex
    
    def _map_vertices_and_duplicates(
        self, obj_0, obj_1
    ):
        is_debug = False
        
        # Prepare kd tree based in origin vertices basic data
        
        vertices_0 = obj_0.get_vertices()

        kd_tree = KDTree(vertices_0)
        
        vertices_1 = obj_1.get_vertices()
        
        self._all_vertices_indices_map = \
            kd_tree.query_ball_point(
                vertices_1, self._query_radius
            )
        
        if is_debug:
            self._debug_all_vertices_map()
      
    # mapping poligons
    def _map_poligons(self, origin_obj, destiny_obj):
        
        is_debug = False
        
        # create the origin ObjPoligonsMatching
        
        poligons_by_vertices =\
            origin_obj.get_index_poligons_by_vertices()
        
        obj_poligons_maching =\
            ObjPoligonsMatching(poligons_by_vertices);

        # get the destiny poligons
        
        destiny_poligons = destiny_obj.get_poligons()
        
        len_destiny_poligons = len(destiny_poligons)
        
        if is_debug:
            
            str_len_destiny_poligons = str(len_destiny_poligons)

            message =\
                "MatchObjData:\t_map_poligons:\t" \
                + str_len_destiny_poligons
            
            print(message)
        
        # iterate each destiny poligon
        for i in range(len_destiny_poligons):
            
            # for each destiny poligon
            
            destiny_poligon = destiny_poligons[i]
            
            if is_debug:
                
                str_i = str(i)
                
                message = "\tpoligon destiny:\t" + str_i

                print(message)
            
            # get the mapped vertices poligon
            #   witch is each possible vertices conversion,
            #   for a poligon
            
            mapped_vertices_poligon = \
                self._get_mapped_destiny_poligon_vertices(
                    destiny_poligon
                )
            
            # get a poligon index and the "poligon vertices"
            #   the first is a index of a origin poligon
            #   the second is the
            
            (poligon_index, poligon_vertices) = \
                obj_poligons_maching.\
                    get_poligon_index(mapped_vertices_poligon)
            
            origin_poligon_map = \
                origin_obj.\
                    get_poligon_vertices_positions_map(
                        poligon_index, poligon_vertices
                    )
                    
            mapped_poligon_indices = {
                'index': poligon_index, 'map': origin_poligon_map
            }

            if is_debug:
                
                str_origin_poligon_map = \
                    self._get_str_poligon_map(
                        mapped_poligon_indices
                    )
                
                message = \
                    "\t\tpoligon origin:\t" +\
                    str_origin_poligon_map

                print(message)
            
            self._mapped_poligons_indices.\
                append(mapped_poligon_indices)
            
            self._len_mapped_poligons_indices += 1

    def _get_str_poligon_map(self, poligon_map):
        
        poligon_index = poligon_map['index']
        
        str_index = str(poligon_index)
        
        str_poligon_map = "index:\t" + str_index + "\tmap:"
        
        is_valid = poligon_index != -1
        
        if is_valid:
            
            vertices_positions_map = poligon_map['map']
            
            for vertex_index in vertices_positions_map:
                
                str_vertex_index = str(vertex_index)
                
                str_poligon_map += "\t" + str_vertex_index
        else:
            str_poligon_map + "\tNone"
            
        return str_poligon_map
        
    def _get_mapped_destiny_poligon_vertices(
        self, destiny_poligon
    ):
        is_debug = False
        
        mapped_vertices_poligon = []
        
        len_destiny_poligon = len(destiny_poligon)
        
        if is_debug:

            message = \
                "\t\tMatchObjData:\t" +\
                "_get_mapped_destiny_poligon_vertices"
            
            print(message)
        
        for i in range(len_destiny_poligon):
            
            destiny_vertex_index = destiny_poligon[i]
            
            # origin_vertex_index = \
            #    self._map_vertices_indices[destiny_vertex_index]
            
            mapped_origin_vertices = []
            
            origin_vertex_indices = \
                self._all_vertices_indices_map[
                    destiny_vertex_index
                ]
            
            len_origin_vertex_indices =\
                len(origin_vertex_indices)
            
            for j in range(len_origin_vertex_indices):
            
                origin_vertex_index = origin_vertex_indices[j]
                
                mapped_origin_vertices.\
                    append(origin_vertex_index)
                
                if is_debug:
                    
                    self._debug_poligon_vertices_map(
                        i, destiny_vertex_index,
                        origin_vertex_index
                    )
                
            mapped_vertices_poligon.append(mapped_origin_vertices)
                
        return mapped_vertices_poligon
    
    # Debug
    
    def _debug_map_vertices(self, indices, distances):
        
        print("MatchObjData\t_debug_map_vertices")
        
        for i in range(self._len_destiny):
            
            index = indices[i]
            
            distance = distances[i]

            str_i = str(i)
            
            str_index = str(index)
            
            str_distance = str(distance)
            
            message =\
                "\t" + str_i + "\t:\t" + str_index +\
                "\tdistance:\t" + str_distance
                
            print(message)
        
        print("")
    
    def _debug_all_vertices_map(self):
        
        len_indices = len(self._all_vertices_indices_map)

        for i in range(len_indices):
            
            vertex_indices_map = self._all_vertices_indices_map[i]

            str_i = str(i)
            
            message = "\t" + str_i + "\t-\t"
            
            len_vertex_indices_map = len(vertex_indices_map)
            
            for j in range(len_vertex_indices_map):
                
                vertex_index = vertex_indices_map[j]
                
                str_vertex_index = str(vertex_index)
                
                message += "\t" + str_vertex_index
                
            print(message)    
    
    def _debug_poligon_vertices_map(
        self, index, destiny_vertex_index, origin_vertex_index
    ):
        str_index = str(index)
        
        str_destiny_vertex_index = str(destiny_vertex_index)
        
        str_origin_vertex_index = str(origin_vertex_index)
        
        message = \
            "\t\t\t\tvertex:\t" + str_index + \
            "\tdestiny:\t" + str_destiny_vertex_index + \
            "\torigin:\t" + str_origin_vertex_index
            
        print(message)
