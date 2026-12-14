from subdivision_levels_matching.aux_map_levels import AuxMapLevels

class NextLevelPolygonGenerator:

    def __init__(
        self, center_vertex_index, polygon_edges, face_mid_points,
        is_debug = False
    ):
        # if is_debug:
            
        #     str_center_vertex_index = str(center_vertex_index)
            
        #     message = "\t\tcenter vertex index:\t" + str_center_vertex_index
            
        #     print(message)

        self._center_vertex_index = center_vertex_index

        self._polygon_edges = polygon_edges

        self._face_mid_points = face_mid_points

        self._next_level_polygons = []

        self._center_quads_indices = [2, 3, 0, 1]

        self._mid_points_quads_indices =\
            [
                {1: 0, 3: 3},
                {0: 0, 2: 1},
                {1: 1, 3: 2},
                {0: 3, 2: 2}
            ]
        
        len_polygon_edges = len(polygon_edges)

        self._init_quads(len_polygon_edges)

        self._set_quads_data(len_polygon_edges, is_debug)
    
    def get_center_vertex_index(self):
        
        return self._center_vertex_index
    
    def get_polygon_edges(self):
        
        return self._polygon_edges
    
    def get_face_mid_points(self):
        
        return self._face_mid_points
    
    def get_next_level_polygons(self):
        
        return self._next_level_polygons

    def _init_quads(self, len_polygon_edges):

        for i in range(len_polygon_edges):

            quad = [None] * len_polygon_edges

            self._next_level_polygons.append(quad)
    
    def _set_quads_data(self, len_polygon_edges, is_debug):

        for i in range(len_polygon_edges):
             
            polygon = self._next_level_polygons[i]
            
            self._set_edge_data(i, polygon)

            self._set_center_vertex_data(i, polygon)

            self._set_mid_points_data(i, polygon)
        
            if is_debug:
                self._debug_quad(i, polygon)
                
        if is_debug:
            print("\n")

    def _set_edge_data(self, edge_index, polygon):

        # set the edge first vertex index

        edge = self._polygon_edges[edge_index]

        vertex_index_0 = edge[0]

        polygon[edge_index] = vertex_index_0

    def _set_center_vertex_data(self, edge_index, polygon):
            # set the center vertex index

        center_quad_index =\
              self._center_quads_indices[edge_index]

        polygon[center_quad_index] =\
              self._center_vertex_index

    def _set_mid_points_data(self, i, polygon):
            
        # set the mid points

        mid_points_quad_dictionaries =\
            self._mid_points_quads_indices[i]

        mid_points_quad_items = \
              mid_points_quad_dictionaries.items()

        for key, value in mid_points_quad_items:

            mid_point = self._face_mid_points[value]

            polygon[key] = mid_point
    
    def _debug_quad(self, quad_index, vertices_indices):
        
        # print("AuxMapLevels:\tdebug_quad")

        str_quad_index = str(quad_index)

        message = "\t\tpolygon:\t" + str_quad_index + "\t-"

        len_vertices_indices = len(vertices_indices)

        for i in range(len_vertices_indices):

            vertex_index = vertices_indices[i]

            str_vertex_index = str(vertex_index)

            message += "\t" + str_vertex_index
        
        print(message)
