class FilesLevelMatcher:
    
    def _match_faces(self, objLevel1, objLevel2):
        
        # SD 1
        
        faces_1 = objLevel1.getFaces();
        
        totalFacesLevel1 = len(faces_1)
        
        # SD 2
        
        faces_2 = objLevel2.getFaces()
        
        totalFacesLevel2 = len(faces_2)
        
        # Aux
        
        currentFaceIndexLevel2 = 0
        
        faceMatches = []
        
        for faceIndexLevel1 in range(totalFacesLevel1):
            
            faceLevel1 = faces_1[faceIndexLevel1]
    
    def _match_face(self, faceLevel1, faces_2, currentFaceIndexLevel2):
        
        lenFaceLevel1 = len(faceLevel1)
        
        for i in range(lenFaceLevel1):
            
            face0 = faces_2[currentFaceIndexLevel2 + i]
        
            
        
