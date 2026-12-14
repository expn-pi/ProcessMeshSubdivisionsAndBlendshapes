from scipy.spatial import KDTree

from subdivision_levels_matching.obj_polygons_matching \
    import ObjPolygonsMatching


class MatchObjData:
    
    def __init__(self, is_to_weld=False):
        
        self._query_radius = 0.0001
        
        # destiny to origin
        
        self._len_destiny = 0;
        
        # self._map_vertices_indices = None
        
        # self._vertices_distances = None
        
        self._mapped_polygons_indices = []
        
        self._len_mapped_polygons_indices = 0
        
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

        self._map_polygons(origin_obj, destiny_obj)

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
        
        self._map_polygons(
            origin_last_level_data, destiny_last_level_data
        )
    
    def get_map_vertices_indices(self):
        
        return self._all_vertices_indices_map
    
    def get_len_mapped_polygons(self):
        
        return self._len_mapped_polygons_indices;
    
    def get_mapped_polygon_indices(
        self, polygon_index
    ):
        return self._mapped_polygons_indices[polygon_index]
    
    # mapping current level
    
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
      
    # mapping polygons
    def _map_polygons(self, origin_obj, destiny_obj):
        
        is_debug = False
        
        # create the origin ObjPolygonsMatching
        
        polygons_by_vertices =\
            origin_obj.get_index_polygons_by_vertices()
        
        obj_polygons_matching =\
            ObjPolygonsMatching(polygons_by_vertices);

        # get the destiny polygons
        
        destiny_polygons = destiny_obj.get_polygons()
        
        len_destiny_polygons = len(destiny_polygons)
        
        if is_debug:
            
            str_len_destiny_polygons = str(len_destiny_polygons)

            message =\
                "MatchObjData:\t_map_polygons:\t" \
                + str_len_destiny_polygons
            
            print(message)
        
        # iterate each destiny polygon
        for i in range(len_destiny_polygons):
            
            # for each destiny polygon
            
            destiny_polygon = destiny_polygons[i]
            
            if is_debug:
                
                str_i = str(i)
                
                message = "\tpolygon destiny:\t" + str_i

                print(message)
            
            # get the mapped vertices polygon
            #   witch is each possible vertices conversion,
            #   for a polygon
            
            mapped_vertices_polygon = \
                self._get_mapped_destiny_polygon_vertices(
                    destiny_polygon
                )
            
            # get a polygon index and the "polygon vertices"
            #   the first is a index of a origin polygon
            #   the second is the
            
            (polygon_index, polygon_vertices) = \
                obj_polygons_matching.\
                    get_polygon_index(mapped_vertices_polygon)
            
            origin_polygon_map = \
                origin_obj.\
                    get_polygon_vertices_positions_map(
                        polygon_index, polygon_vertices
                    )
                    
            mapped_polygon_indices = {
                'index': polygon_index, 'map': origin_polygon_map
            }

            if is_debug:
                
                str_origin_polygon_map = \
                    self._get_str_polygon_map(
                        mapped_polygon_indices
                    )
                
                message = \
                    "\t\tpolygon origin:\t" +\
                    str_origin_polygon_map

                print(message)
            
            self._mapped_polygons_indices.\
                append(mapped_polygon_indices)
            
            self._len_mapped_polygons_indices += 1

    def _get_str_polygon_map(self, polygon_map):
        
        polygon_index = polygon_map['index']
        
        str_index = str(polygon_index)
        
        str_polygon_map = "index:\t" + str_index + "\tmap:"
        
        is_valid = polygon_index != -1
        
        if is_valid:
            
            vertices_positions_map = polygon_map['map']
            
            for vertex_index in vertices_positions_map:
                
                str_vertex_index = str(vertex_index)
                
                str_polygon_map += "\t" + str_vertex_index
        else:
            str_polygon_map + "\tNone"
            
        return str_polygon_map
        
    def _get_mapped_destiny_polygon_vertices(
        self, destiny_polygon
    ):
        is_debug = False
        
        mapped_vertices_polygon = []
        
        len_destiny_polygon = len(destiny_polygon)
        
        if is_debug:

            message = \
                "\t\tMatchObjData:\t" +\
                "_get_mapped_destiny_polygon_vertices"
            
            print(message)
        
        for i in range(len_destiny_polygon):
            
            destiny_vertex_index = destiny_polygon[i]
            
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
                    
                    self._debug_polygon_vertices_map(
                        i, destiny_vertex_index,
                        origin_vertex_index
                    )
                
            mapped_vertices_polygon.append(mapped_origin_vertices)
                
        return mapped_vertices_polygon
    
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
    
    def _debug_polygon_vertices_map(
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
