import os
import trimesh

class ObjFileProcessor:
    
    def __init__(self):
        
        self._lines = []

    def load_and_modify(self, file_path, scale_factor):
        
        self._lines = []
        
        # Open the file and process it line by line
        with open(file_path, 'r') as file:
            
            lines = file.readlines()

        # Modify the lines containing vertices (lines starting with 'v ')
        for line in lines:
            
            # Line representing a vertex
            
            if line.startswith('v '):
                
                # Split the line into parts
                parts = line.split()
                
                # Get the x, y, and z values
                x, y, z = map(float, parts[1:4])
                
                # Apply scaling
                x *= scale_factor
                y *= scale_factor
                z *= scale_factor

                # Apply 180-degree rotation on the Y axis (invert x and z)

                x = -x
                z = -z
                
                z += 0.028

                # Reconstruct the modified line
                modified_line = f"v {x} {y} {z}\n"
                
                self._lines.append(modified_line)
                
            else:
                
                # Keep other lines intact
                self._lines.append(line)

    def save_modified_obj(self, output_path):
        
        # Save the file with the modified vertices
        with open(output_path, 'w') as file:
            
            file.writelines(self._lines)
