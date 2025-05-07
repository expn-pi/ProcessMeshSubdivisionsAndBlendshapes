import struct

class ObjDataManager:
    
    def __init__(self):
        
        self._vertices = []
        
        self._len_vertices = 0
        
        self._poligons = []
        
        self._len_poligons = 0
        
        self._poligons_by_vertices = [];
    
    def load_file(self, path):

        file = open(path, 'r')
            
        for line in file:
            
            self._read_line(line)
            
        file.close()
    
    def load_binary(self, path):
        
        file = open(path, 'rb')
        
        self._load_vertices_binary(file)
        
        self._load_poligon_binary(file)
        
        file.close()

    def save(self, path):
        
        file = open(path, 'w')
        
        self._save_vertices(file)
        
        file.write("")
        
        self._save_poligons(file)
        
        file.close()
 
    def save_binary(self, path):
        
        file  = open(path, "wb")
        
        self._save_binary_vertices(file)
        
        self._save_binary_poligons(file)
        
        file.close()

    def set_external_data(self, vertices, poligons):
        
        self._vertices = vertices
        
        self._len_vertices = len(vertices)
        
        self._poligons = poligons
        
        self._len_poligons = len(poligons)
    
    def set_basic_subdivision_level_data(self, len_vertices, poligons):
        
        is_debug = False
        
        if is_debug:
            
            str_len_vertices = str(len_vertices)
            
            message = \
                "ObjDataManager:\tset_basic_subdivision_level_data:\t" + \
                str_len_vertices
                
            print(message)
        
        self._len_vertices = len_vertices
        
        self._poligons = poligons
        
        self._len_poligons = len(poligons)
    
    def get_len_vertices(self):
        
        return self._len_vertices
        
    def get_vertices(self):

        return self._vertices
    
    def get_len_poligons(self):
        
        return self._len_poligons;
        
    def get_poligons(self):
        
        return self._poligons
    
    def get_index_poligons_by_vertices(self):
        
        is_debug = False
        
        self._init_poligons_by_vertices()
        
        if is_debug:
            
            str_len_vertices = str(self._len_vertices)
            
            message =\
                "ObjDataManager:\tindex_poligons_by_vertices\t" + \
                str_len_vertices
                
            print(message)
            
        for i in range(self._len_poligons):
            
            if is_debug:
                
                str_i = str(i)
                
                message = "\tpoligon:\t" + str_i
                
                print(message)
                
            self._index_poligon_by_vertices(i)
        
        return self._poligons_by_vertices
    
    def get_poligon_vertices_positions_map(
        self, poligon_index, poligon_destiny
    ):
        
        is_debug = False
        
        if is_debug:
            
            str_poligon_index = str(poligon_index)
            
            message = \
                "_get_vertices_positions_map:\t" + str_poligon_index
                
            print(message)
        
        # get the matched poligon origin
        poligon_origin = self._poligons[poligon_index]
        
        len_poligon_destiny = len(poligon_destiny)
        
        vertices_positions_map = []
        
        # iterate each destiny poligon vertex
        for i in range(len_poligon_destiny):
            
            #get the destiny vertex
            vertex_destiny = poligon_destiny[i]
            
            vertex_position = \
                self._get_poligon_vertex_position(
                    vertex_destiny, poligon_origin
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
            
            vertex = self._getVertex(line)
            
            if is_debug:
                
                sCountVertices = str(self._len_vertices)
                
                sVertex = self._get_debug_vertex(vertex)
                    
                message = sCountVertices + "\t:\tvertice:\t" + sVertex
                    
                print(message)
                
            self._vertices.append(vertex)
            
            self._len_vertices += 1
            
        if line.startswith('f '):
            
            poligon = self._get_poligon(line)
            
            if is_debug:
                
                str_count_poligons = str(self._len_poligons)
                
                str_poligon = self._get_debug_poligon(poligon)
                
                message =\
                    str_count_poligons +\
                    "\t:\tpoligon:\t" + str_poligon
                    
                print(message)
                
            self._poligons.append(poligon)
            
            self._len_poligons += 1
    
    def _getVertex(self, line):
        
        isDebug = False
        
        coordinates = []
        
        tokens_0 = line.strip()
        
        tokens_1 = tokens_0.split()
        
        if isDebug:
            
            print(tokens_0)
            
            print(tokens_1)
            
        tokensToRead = tokens_1[1:]
        
        for token in tokensToRead:
            
            coordinate = float(token)
            
            coordinates.append(coordinate)
        
        return coordinates
        
    def _get_poligon(self, line):
        
        isDebug = False
        
        indices = []
        
        tokens_0 = line.strip()
        
        tokens_1 = tokens_0.split()
        
        if isDebug:
            
            print(tokens_0)
            
            print(tokens_1)
        
        tokensToRead = tokens_1[1:]
        
        for token in tokensToRead:
            
            tokenSplit =  token.split('/')
            
            str_vertex_index = tokenSplit[0]
            
            vertex_file_index = int(str_vertex_index)
            
            vertex_index = vertex_file_index-1
            
            indices.append(vertex_index)
        
        return indices
    
    def _load_vertices_binary(self, file):
        
        self._vertices = []
        
        self._len_vertices = self._read_file_number('i', file)
        
        for i in range(self._len_vertices):
            
            vertex = []
            
            for j in range(3):
                
                coordinate = self._read_file_number('f', file)
                
                vertex.append(coordinate)
            
            self._vertices.append(vertex)
    
    def _load_poligon_binary(self, file):
        
        self._poligons = []
        
        self._len_poligons =  self._read_file_number('i', file)
        
        for i in range(self._len_poligons):
            
            len_poligon = self._read_file_number('i', file)
            
            poligon =[]
            
            for i in range(len_poligon):
                
                vertex_index = self._read_file_number('i', file)
                
                poligon.append(vertex_index)
            
            self._poligons.append(poligon)
        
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

    def _save_poligons(self, file):
        
        for i in range(self._len_poligons):
            
            poligon = self._poligons[i]
            
            line = "f"
            
            for vertex_index in poligon:
                
                file_vertext_index = vertex_index + 1
                
                str_file_vertext_index = str(file_vertext_index)
                
                line += " " + str_file_vertext_index
                
            line += "\n"
            
            file.write(line)
    
    def _save_binary_vertices(self, file):
        
        sp_len_vertices = struct.pack('i', self._len_vertices)
        
        file.write(sp_len_vertices)

        for i in range(self._len_vertices):
            
            vertex = self._vertices[i]
            
            for j in range(3):
                
                coordinate = vertex[j]
                
                sp_coordinate = struct.pack('f', coordinate)
                
                file.write(sp_coordinate)
            
    def _save_binary_poligons(self, file):
        
        sp_len_poligons = struct.pack('i', self._len_poligons)
        
        file.write(sp_len_poligons)
        
        for i in range(self._len_poligons):
            
            poligon = self._poligons[i]
            
            len_poligon = len(poligon)
            
            sp_len_poligon = struct.pack('i', len_poligon)
            
            file.write(sp_len_poligon)
            
            for j in range(len_poligon):
        
                vertex_index = poligon[j]
                
                sp_vertex_index = struct.pack('i', vertex_index)
                
                file.write(sp_vertex_index)
    # index the data
    
    def _init_poligons_by_vertices(self):
        
        for i in range(self._len_vertices):
            
            poligons_index_set = set([])
            
            self._poligons_by_vertices.append(poligons_index_set)
    
    def _index_poligon_by_vertices(self, poligon_index):
        
        is_debug = False
        
        poligon = self._poligons[poligon_index]
        
        len_poligon = len(poligon)
        
        if is_debug:
            
            str_poligon_index = str(poligon_index)
            
            message = \
                "\t\t_index_poligon_by_vertices:\t" + str_poligon_index
            
            print(message)

        for i in range(len_poligon):
            
            vertex_index = poligon[i]
            
            if is_debug:
                
                str_vertex_index = str(vertex_index)
                
                message = \
                    "\t\tadded to vertex:\t" + str_vertex_index
                
                print(message)
            
            poligons_index_set = \
                self._poligons_by_vertices[vertex_index]
            
            poligons_index_set.add(poligon_index)
            
            self._poligons_by_vertices[vertex_index] = \
                poligons_index_set

    # NOT IN USE YEAT

    def _get_poligon_vertex_position(self, vertex_index_to_find, poligon):
        
        len_poligon = len(poligon)
        
        for i in range(len_poligon):
            
            actual_vertex_index = poligon[i]
            
            is_equal = actual_vertex_index == vertex_index_to_find
            
            if is_equal:
                
                return i
        
        message = "Vertex index not found! Is really the same poligon?"
        
        raise Exception(message)
        
    # debug
    
    def _get_debug_vertex(self, vertex):
        
        sVertex = "";
        
        for coordinate in vertex:
            
            sCoord = str(coordinate)
            
            sVertex += sCoord + "\t"
        
        return sVertex
    
    def  _get_debug_poligon(self, poligon):
        
        str_poligon = ""
        
        for index in poligon:
            
            sIndex = str(index)
            
            str_poligon += sIndex + "\t"
        
        return str_poligon
    
    # auxiliare
    
    def _read_file_number(self, number_type, file):
        
        sp_number = file.read(4)
        
        packed_number = struct.unpack(number_type, sp_number)
        
        return packed_number[0]
    
    
            
        
            
