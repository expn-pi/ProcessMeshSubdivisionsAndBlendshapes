import os

from ObjFileProcessor import ObjFileProcessor

class ProcessObjFiles:
    
    def __init__(self, base_path):
        
        self._base_path = base_path
        
        self._subfolders = ["-1", "0", "1"]
        
        self._obj_files = []
        
        self._objProcessor = ObjFileProcessor()        

    
    def find_obj_files(self):
            
        self._obj_files.clear()

        #for subfolder in self._subfolders:
            
        #     folder_path = os.path.join(self._base_path, subfolder)
        
        #     self._findFilesInFolder(folder_path)
        
        self._findFilesInFolder(self._base_path)
            
    
    def get_obj_files(self):
        
        return self._obj_files
    
    # Debug
    
    def print_obj_files(self):
        
        for obj_file in self._obj_files:
            
            print(obj_file)
            
    # private
    
    def _findFilesInFolder(self, folder_path):
        
        if os.path.isdir(folder_path):
            
            for file in os.listdir(folder_path):
                
                if file.lower().endswith(".obj"):
                    
                    print(file)
                    
                    filePath = os.path.join(folder_path, file)
                    
                    # Load the file and modify the vertices
                    self._objProcessor.load_and_modify(filePath, 0.0254)  
                    
                    # Save the modified file
                    
                    newFile = "_" + file;
                    
                    outputPath = os.path.join(folder_path, newFile)
                    
                    self._objProcessor.save_modified_obj(outputPath)  

    
    

    