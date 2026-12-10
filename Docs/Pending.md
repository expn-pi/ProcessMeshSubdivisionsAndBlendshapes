# Pending items

Updated on 2026-12-10.

## Mesh formats

### 1. Both formats in the main process

The main process must read and write OBJ and CMF (see `MeshFormats.md`). The idea is to choose the reader by the file extension and the output format by an option.

### 2. UVs

The UVs are lost in both formats and in the projection, and they matter. In ZBrush's OBJ files, the UVs have a numbering of their own, apart from that of the vertices, and the projection would have to carry them from one level to the next as well. It needs study before being implemented.

## Projection

### 3. Closing the destination mesh

"Close" is defined in the glossary of `CLAUDE.md`. Today the code closes nothing. What already works is what comes after: when the destination mesh arrives closed, made that way outside the code, as the `Welded` test mesh, the projection gives each vertex of the seam the average of the two sides of the original, along the whole seam. So the projection would not need to change. What is missing is the step that closes the first level of the destination mesh before the projection, and the writing of that closed first level, so that the levels can be used in ZBrush. The `is_to_weld` option stays in the code, with no effect, as a reminder: it is the option that will turn this step on.

### 4. Overlapping vertices that the destination mesh keeps apart

Very low priority. When the original has overlapping vertices and the destination mesh keeps them apart, those of the first level go to the average of their positions at the highest level, and the two sides of the opening meet at those points. The vertices that the subdivision creates along the opening keep, each one, its own position. Each vertex should keep the position of its own vertex in the original. The deviation is half the distance between the two vertices at the highest level, and it is not bounded by the matching distance: in the `ToWeld` test mesh, each vertex moved about a sixth of an edge of the third level. Tests with real meshes are needed to know the size of the deviation. A possible way out is to take the map of the first level from the matched faces, and not only from the radius search. The priority is very low because the originals usually have no overlapping vertices.

## Code

### 5. Names with typos

Rename, with the author's approval: `auxiliare` (`auxiliary`), `poligon` (`polygon`), which appears all over the code, and smaller ones, such as `leve` (`level`), `vertext` (`vertex`), `blenshapes` (`blendshapes`), `YEAT` (`YET`) and "Not founded!" ("Not found!").

### 6. Leftovers in the converter

In `OBJFilesCompactor`, when a whole folder is converted, the call that converts each file is inside `if is_debug:`, and it works only because the flag is on. The `_convert_obj_files_to_cmf` method is a copy that converts the other way and is not used. And a leftover message ("Enter in right one?") is printed in the conversion from CMF to OBJ.

### 7. `get_destiny_next_level_data`, unused

In `NextSubdivisionLevelIndicesGenerator`, this method uses attributes and methods that the class does not have, and nothing calls it. It seems to have been copied from another class.

### 8. `FilesLevelMatcher.py`, an abandoned beginning

It is a first, unfinished attempt, which matched the faces of one level with those of the next. Nothing uses this file, and the reason it was abandoned is not known. It remains to decide whether it goes away.

### 9. The inches script

In `scale_and_rotate`, the input folder and the offset of 0.028 in Z are fixed in the code. `trimesh` is imported without being used and, since it is not installed in the project's environment, the script stops at that import. The modules import each other without the package path, so the script runs only from its own folder. It remains to decide whether it stays as it is, gets parameters or goes away.

## Documentation

### 10. License

If the repository becomes public, it needs a license.
