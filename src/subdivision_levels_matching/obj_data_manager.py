import struct

class ObjDataManager:
    
    def __init__(self):
        
        self._vertices = []
        
        self._len_vertices = 0
        
        self._polygons = []
        
        self._len_polygons = 0
        
        self._polygons_by_vertices = [];
    
    def load_file(self, path):

        file = open(path, 'r')
            
        for line in file:
            
            self._read_line(line)
            
        file.close()
    
    def load_binary(self, path):
        
        file = open(path, 'rb')
        
        self._load_vertices_binary(file)
        
        self._load_polygon_binary(file)
        
        file.close()

    def save(self, path):
        
        file = open(path, 'w')
        
        self._save_vertices(file)
        
        file.write("")
        
        self._save_polygons(file)
        
        file.close()
 
    def save_binary(self, path):
        
        file  = open(path, "wb")
        
        self._save_binary_vertices(file)
        
        self._save_binary_polygons(file)
        
        file.close()

    def set_external_data(self, vertices, polygons):
        
        self._vertices = vertices
        
        self._len_vertices = len(vertices)
        
        self._polygons = polygons
        
        self._len_polygons = len(polygons)
    
    def set_basic_subdivision_level_data(
        self, len_vertices, polygons
    ):
        is_debug = False
        
        if is_debug:
            
            str_len_vertices = str(len_vertices)
            
            message = \
                "ObjDataManager:" +\
                "\tset_basic_subdivision_level_data:\t" + \
                str_len_vertices
                
            print(message)
        
        self._len_vertices = len_vertices
        
        self._polygons = polygons
        
        self._len_polygons = len(polygons)
    
    def get_len_vertices(self):
        
        return self._len_vertices
        
    def get_vertices(self):

        return self._vertices
    
    def get_len_polygons(self):
        
        return self._len_polygons;
        
    def get_polygons(self):
        
        return self._polygons
    
    def get_index_polygons_by_vertices(self):
        
        is_debug = False
        
        self._init_polygons_by_vertices()
        
        if is_debug:
            
            str_len_vertices = str(self._len_vertices)
            
            message =\
                "ObjDataManager:\t" +\
                    "index_polygons_by_vertices\t" + \
                        str_len_vertices
                
            print(message)
            
        for i in range(self._len_polygons):
            
            if is_debug:
                
                str_i = str(i)
                
                message = "\tpolygon:\t" + str_i
                
                print(message)
                
            self._index_polygon_by_vertices(i)
        
        return self._polygons_by_vertices
    
    def get_polygon_vertices_positions_map(
        self, polygon_index, polygon_destiny
    ):
        
        is_debug = False
        
        if is_debug:
            
            str_polygon_index = str(polygon_index)
            
            message = \
                "get_polygon_vertices_positions_map:\t" +\
                    str_polygon_index
                
            print(message)
        
        # get the matched polygon origin
        polygon_origin = self._polygons[polygon_index]
        
        len_polygon_destiny = len(polygon_destiny)
        
        vertices_positions_map = []
        
        # iterate each destiny polygon vertex
        for i in range(len_polygon_destiny):
            
            #get the destiny vertex
            vertex_destiny = polygon_destiny[i]
            
            vertex_position = \
                self._get_polygon_vertex_position(
                    vertex_destiny, polygon_origin
                )
            
            if is_debug:
                
                str_vertex_destiny = str(vertex_destiny)
                
                str_vertex_position = str(vertex_position)
                
                message = \
                    "\tindex:\t" + str_vertex_destiny + \
                    "\tposition:\t" + str_vertex_position
                    
                print(message)
                
            vertices_positions_map.append(vertex_position)
            
        return vertices_positions_map
    
    # persistence
    
    #    load a file        

    def _read_line(self, line):
        
        is_debug = False
                
        if line.startswith('v '):
            
            vertex = self._get_vertex(line)
            
            if is_debug:
                
                str_count_vertices = str(self._len_vertices)
                
                str_vertex = self._get_debug_vertex(vertex)
                    
                message = \
                    str_count_vertices +\
                        "\t:\tvertex:\t" + str_vertex
                    
                print(message)
                
            self._vertices.append(vertex)
            
            self._len_vertices += 1
            
        if line.startswith('f '):
            
            polygon = self._get_polygon(line)
            
            if is_debug:
                
                str_count_polygons = str(self._len_polygons)
                
                str_polygon = self._get_debug_polygon(polygon)
                
                message =\
                    str_count_polygons +\
                    "\t:\tpolygon:\t" + str_polygon
                    
                print(message)
                
            self._polygons.append(polygon)
            
            self._len_polygons += 1
    
    def _get_vertex(self, line):
        
        is_debug = False
        
        coordinates = []
        
        tokens_0 = line.strip()
        
        tokens_1 = tokens_0.split()
        
        if is_debug:
            
            print(tokens_0)
            
            print(tokens_1)
            
        tokens_to_read = tokens_1[1:]
        
        for token in tokens_to_read:
            
            coordinate = float(token)
            
            coordinates.append(coordinate)
        
        return coordinates
        
    def _get_polygon(self, line):
        
        is_debug = False
        
        indices = []
        
        tokens_0 = line.strip()
        
        tokens_1 = tokens_0.split()
        
        if is_debug:
            
            print(tokens_0)
            
            print(tokens_1)
        
        tokens_to_read = tokens_1[1:]
        
        for token in tokens_to_read:
            
            token_split =  token.split('/')
            
            str_vertex_index = token_split[0]
            
            vertex_file_index = int(str_vertex_index)
            
            vertex_index = vertex_file_index-1
            
            indices.append(vertex_index)
        
        return indices
    
    def _load_vertices_binary(self, file):
        
        self._vertices = []
        
        self._len_vertices =\
            self._read_file_number('i', file)
        
        for i in range(self._len_vertices):
            
            vertex = []
            
            for j in range(3):
                
                coordinate =\
                    self._read_file_number('f', file)
                
                vertex.append(coordinate)
            
            self._vertices.append(vertex)
    
    def _load_polygon_binary(self, file):
        
        self._polygons = []
        
        self._len_polygons =\
            self._read_file_number('i', file)
        
        for i in range(self._len_polygons):
            
            len_polygon =\
                self._read_file_number('i', file)
            
            polygon =[]
            
            for i in range(len_polygon):
                
                vertex_index =\
                    self._read_file_number('i', file)
                
                polygon.append(vertex_index)
            
            self._polygons.append(polygon)
        
    #    save a file
    
    def _save_vertices(self, file):
        
        for i in range(self._len_vertices):
            
            vertex = self._vertices[i]
            
            line = "v"
            
            for coordinate in vertex:
                
                str_coordinate = str(coordinate)
                
                line += " " + str_coordinate
            
            line += "\n"
            
            file.write(line)

    def _save_polygons(self, file):
        
        for i in range(self._len_polygons):
            
            polygon = self._polygons[i]
            
            line = "f"
            
            for vertex_index in polygon:
                
                file_vertex_index = vertex_index + 1
                
                str_file_vertex_index = str(file_vertex_index)
                
                line += " " + str_file_vertex_index
                
            line += "\n"
            
            file.write(line)
    
    def _save_binary_vertices(self, file):
        
        sp_len_vertices =\
            struct.pack('i', self._len_vertices)
        
        file.write(sp_len_vertices)

        for i in range(self._len_vertices):
            
            vertex = self._vertices[i]
            
            for j in range(3):
                
                coordinate = vertex[j]
                
                sp_coordinate =\
                    struct.pack('f', coordinate)
                
                file.write(sp_coordinate)
            
    def _save_binary_polygons(self, file):
        
        sp_len_polygons =\
            struct.pack('i', self._len_polygons)
        
        file.write(sp_len_polygons)
        
        for i in range(self._len_polygons):
            
            polygon = self._polygons[i]
            
            len_polygon = len(polygon)
            
            sp_len_polygon = struct.pack('i', len_polygon)
            
            file.write(sp_len_polygon)
            
            for j in range(len_polygon):
        
                vertex_index = polygon[j]
                
                sp_vertex_index =\
                    struct.pack('i', vertex_index)
                
                file.write(sp_vertex_index)
    # index the data
    
    def _init_polygons_by_vertices(self):
        
        for i in range(self._len_vertices):
            
            polygons_index_set = set([])
            
            self._polygons_by_vertices.append(polygons_index_set)
    
    def _index_polygon_by_vertices(
        self, polygon_index
    ):
        
        is_debug = False
        
        polygon = self._polygons[polygon_index]
        
        len_polygon = len(polygon)
        
        if is_debug:
            
            str_polygon_index = str(polygon_index)
            
            message = \
                "\t\t_index_polygon_by_vertices:\t" +\
                str_polygon_index
            
            print(message)

        for i in range(len_polygon):
            
            vertex_index = polygon[i]
            
            if is_debug:
                
                str_vertex_index = str(vertex_index)
                
                message = \
                    "\t\tadded to vertex:\t" + str_vertex_index
                
                print(message)
            
            polygons_index_set = \
                self._polygons_by_vertices[vertex_index]
            
            polygons_index_set.add(polygon_index)
            
            self._polygons_by_vertices[vertex_index] = \
                polygons_index_set

    # NOT IN USE YET

    def _get_polygon_vertex_position(
        self, vertex_index_to_find, polygon
    ):
        
        len_polygon = len(polygon)
        
        for i in range(len_polygon):
            
            current_vertex_index = polygon[i]
            
            is_equal = current_vertex_index == vertex_index_to_find
            
            if is_equal:
                
                return i
        
        message =\
            "Vertex index not found! Is really the same polygon?"
        
        raise Exception(message)
        
    # debug
    
    def _get_debug_vertex(self, vertex):
        
        str_vertex = "";
        
        for coordinate in vertex:
            
            str_coord = str(coordinate)
            
            str_vertex += str_coord + "\t"
        
        return str_vertex
    
    def  _get_debug_polygon(self, polygon):
        
        str_polygon = ""
        
        for index in polygon:
            
            str_index = str(index)
            
            str_polygon += str_index + "\t"
        
        return str_polygon
    
    # auxiliary
    
    def _read_file_number(self, number_type, file):
        
        sp_number = file.read(4)
        
        packed_number = struct.unpack(number_type, sp_number)
        
        return packed_number[0]
