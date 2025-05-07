from subdivision_levels_matching.aux_map_levels import AuxMapLevels

from subdivision_levels_matching.next_level_poligon_generator \
    import NextLevelPoligonGenerator
    
from subdivision_levels_matching.obj_data_manager import ObjDataManager

class NextSubdivisionLevelIndicesGenerator:

    def __init__(self, actual_model_level):
        
        # initialize

        self._actual_model_level = actual_model_level

        # vertex

        self._actual_vertices = []
        self._count_actual_vertices = 0
        self._count_next_vertices = 0

        self._get_vertices_data()

        # faces

        self._len_actual_poligons= 0
        self._actual_poligons = []

        self._get_poligons_data()

        # edges

        self._edges = [None] * self._count_actual_vertices
        
        # map levels
        
        self._next_poligons_map = []
        
        self._get_next_level_poligons()
    
    def get_destiny_next_level_data(self, origin_next_level_data):
        
        is_debug = False

        destiny_next_level_data = ObjDataManager()
        
        destiny_next_poligons = \
            self._destiny_next_indices.get_all_next_level_poligons()
        
        if is_debug:
            
            self._debug_poligons(destiny_next_poligons)
        
        #
        
        self._next_level_orign_vertices =\
            origin_next_level_data.get_vertices()
        
        len_next_level_destiny_vertices = \
            self._destiny_next_indices.get_len_next_level_destiny_vertices()
            
        self._next_level_destiny_vertices = \
            [None] * len_next_level_destiny_vertices;
            
        self._get_poligons_vertices_positions()
        
        destiny_next_level_data.set_external_data(
            self._next_level_destiny_vertices, destiny_next_poligons
        )
        
        return destiny_next_level_data
    
    def get_next_level_data(self):
        
        next_level_data = ObjDataManager()
        
        next_level_poligons = self.get_all_next_level_poligons()
        
        next_level_data.\
            set_basic_subdivision_level_data(
                self._count_next_vertices, next_level_poligons
            )
        
        return next_level_data
    
    def get_len_next_level_destiny_vertices(self):
        
        return self._count_next_vertices
            
    def get_next_level_center_vertex_index(self, poligon_index):
        
        next_poligon_map = self._next_poligons_map[poligon_index]
        
        return next_poligon_map.get_center_vertex_index()
    
    def get_next_level_mid_points(self, poligon_index):
        
        next_poligon_map = self._next_poligons_map[poligon_index]
        
        return next_poligon_map.get_face_mid_points()
    
    def get_next_level_poligons(self, poligon_index):
        
        next_poligon_map = self._next_poligons_map[poligon_index]
        
        return next_poligon_map.get_next_level_poligons()
    
    def get_all_next_level_poligons(self):
        
        all_next_level_poligons = []
        
        for i in range(self._len_actual_poligons):
            
            next_level_poligons = self.get_next_level_poligons(i)
            
            len_next_level_poligons = len(next_level_poligons)
            
            for j in range(len_next_level_poligons):
                
                poligon = next_level_poligons[j]
                
                all_next_level_poligons.append(poligon)
        
        return all_next_level_poligons
        
    # get vertices data

    def _get_vertices_data(self):

        len_vertices = self._actual_model_level.get_len_vertices()
        
        self._count_actual_vertices = len_vertices

        self._count_next_vertices = len_vertices
        

    # get faces data

    def _get_poligons_data(self):

        self._actual_poligons = self._actual_model_level.get_poligons()

        self._len_actual_poligons = len(self._actual_poligons)

    # get the next level poligons

    def _get_next_level_poligons(self):

        is_debug = False
        is_details = False
        
        if is_debug:
            
            message = \
                "\tNextSubdivisionLevelIndicesGenerator:\t" + \
                "_get_next_level_poligons"
            
            print(message)

        for i in range(self._len_actual_poligons):

            if is_debug:

                str_i = str(i)

                message = "\t\tactual poligon:\t" + str_i
                
                if is_details:
                    
                    message += "\n"

                print(message)

            poligon = self._actual_poligons[i]

            len_face = len(poligon)

            poligon_edges = self._get_poligon_edges(len_face, poligon)

            edge_mid_points = \
                self._get_edges_midPoints(len_face, poligon_edges)
            
            center_vertex = self._get_next_valid_vertex_index()
            
            next_level_poligon =\
                NextLevelPoligonGenerator(
                    center_vertex, poligon_edges,
                    edge_mid_points, is_debug
                )
            
            self._next_poligons_map.append(next_level_poligon)
        
        if is_details:
            print("")

    #   get the edges of the poligon
    def _get_poligon_edges(self, len_face, face):

        is_debug = False

        first_vertex_index = face[0]

        last_vertex_index = first_vertex_index

        face_edges = []

        for i in range(1, len_face):

            next_vertex_index = face[i]

            edge = [last_vertex_index, next_vertex_index]

            face_edges.append(edge)

            if is_debug:
                
                edge_index = i - 1
                
                AuxMapLevels.\
                    debug_edge(
                        edge_index, last_vertex_index, next_vertex_index
                    )

            last_vertex_index = next_vertex_index

        edge = [last_vertex_index, first_vertex_index]

        face_edges.append(edge)

        if is_debug:

            AuxMapLevels.\
                debug_edge(
                    i, last_vertex_index, first_vertex_index
                )

        return face_edges
    
    #   get the mid points of the edges
    def _get_edges_midPoints(self, len_face, faces_edges):
        
        is_debug = False
        
        faces_mid_points = []
        
        if is_debug:
            
            print("_get_edges_midPoints")
            
        for i in range(len_face):
                
            edge = faces_edges[i]
            
            mid_point_index = self._get_edge_mid_point_index(edge)
            
            if is_debug:
                
                str_i = str(i)
                
                str_mid_point_index = str(mid_point_index)
                
                message = "\t" + str_i + "\t:\t" + str_mid_point_index
                
                print(message)

            faces_mid_points.append(mid_point_index)

        return faces_mid_points
    
    #       get the mid point index

    def _get_edge_mid_point_index(self, edge):

        [edge_0, edge_1] = edge

        vertex_0, vertex_1 = \
            AuxMapLevels.\
                get_sorted_int_pair(
                    edge_0, edge_1
                )

        edge_root = self._edges[vertex_0]

        isRootNone = edge_root is None

        if isRootNone:
            
            return \
                self._create_vertex_edge_mid_point(\
                    vertex_0, vertex_1
                )

        else:
            isContainsChild = vertex_1 in edge_root

            if isContainsChild:

                return edge_root[vertex_1]

            else:
               return\
                    self._create_edge_mid_point(
                        edge_root, vertex_0, vertex_1
                    )

    #           init a dictionar for the fist vertex index 
    #               and assign the second vertex index as the key
    #                   for their midpoint index
    def _create_vertex_edge_mid_point(self, vertex_0, vertex_1):
        
        is_debug = False

        mid_point_index = self._get_next_valid_vertex_index()
        
        edge = {vertex_1: mid_point_index}
            
        self._edges[vertex_0] = edge
       
        if is_debug:

            AuxMapLevels.\
                debug_mid_point_data(\
                    vertex_0, vertex_1, mid_point_index\
                )

        return mid_point_index
    
    #           set the second vertex index as the key
    #               of first vertex index dictionary
    #                   for their midpoint index
    def _create_edge_mid_point(self, edge_root, vertex_0, vertex_1):

        is_debug = False

        mid_point_index = self._get_next_valid_vertex_index()

        edge_root[vertex_1] = mid_point_index

        if is_debug:

            AuxMapLevels.debug_mid_point_data(\
                vertex_0, vertex_1, mid_point_index\
            )

        return mid_point_index
    
    def _get_next_valid_vertex_index(self):
        
        next_valid_vertex_index = self._count_next_vertices
        
        self._count_next_vertices += 1
        
        return next_valid_vertex_index
        
        
    
    