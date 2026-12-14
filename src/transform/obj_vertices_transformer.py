import math

class ObjVerticesTransformer:
    
    def __init__(self, scale, y_rotation, offset):
        
        self._scale = scale
        
        radians = math.radians(y_rotation)
        
        cos = math.cos(radians)
        
        sin = math.sin(radians)
        
        # rounded, so that multiples of 90 degrees give exact values
        
        self._cos = round(cos, 15)
        
        self._sin = round(sin, 15)
        
        self._offset_x = offset[0]
        
        self._offset_y = offset[1]
        
        self._offset_z = offset[2]
        
        self._lines = []
    
    def transform(self, path):
        
        self._lines = []
        
        file = open(path, 'r')
        
        for line in file:
            
            self._read_line(line)
        
        file.close()
    
    def save(self, path):
        
        file = open(path, 'w')
        
        file.writelines(self._lines)
        
        file.close()
    
    # private
    
    def _read_line(self, line):
        
        is_vertex = line.startswith('v ')
        
        if is_vertex:
            
            vertex_line = self._get_transformed_vertex_line(line)
            
            self._lines.append(vertex_line)
        
        else:
            
            self._lines.append(line)
    
    def _get_transformed_vertex_line(self, line):
        
        tokens = line.split()
        
        x = float(tokens[1])
        
        y = float(tokens[2])
        
        z = float(tokens[3])
        
        scaled_x = x * self._scale
        
        scaled_y = y * self._scale
        
        scaled_z = z * self._scale
        
        rotated_x = scaled_x * self._cos + scaled_z * self._sin
        
        rotated_z = scaled_z * self._cos - scaled_x * self._sin
        
        moved_x = rotated_x + self._offset_x
        
        moved_y = scaled_y + self._offset_y
        
        moved_z = rotated_z + self._offset_z
        
        str_x = str(moved_x)
        
        str_y = str(moved_y)
        
        str_z = str(moved_z)
        
        return "v " + str_x + " " + str_y + " " + str_z + "\n"
