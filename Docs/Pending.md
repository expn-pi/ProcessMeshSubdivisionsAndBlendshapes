# Pending items

Updated on 2026-12-09.

## Mesh formats

### 1. Both formats in the main process

The main process must read and write OBJ and CMF (see `MeshFormats.md`). The idea is to choose the reader by the file extension and the output format by an option.

### 2. UVs

The UVs are lost in both formats and in the projection, and they matter. In ZBrush's OBJ files, the UVs have a numbering of their own, apart from that of the vertices, and the projection would have to carry them from one level to the next as well. It needs study before being implemented.

## Projection

### 3. The `is_to_weld` option has no effect

The welding always happens, with the option on or off (see `Projection.md`). It remains to decide whether the option leaves the code or starts working.

### 4. The sum of the welding changes the original's data

To average the welded vertices, the sum starts on the original's vertex itself, which is left changed. So running the projection twice with the same object gives a wrong result the second time: in a test with the ToWeld mesh, 7 of the 81 vertices came out different.

### 5. The `Destiny` folder must exist

The projection of the blend shapes writes to `files/<folder>/Destiny` without creating the folder, and stops with an error if it does not exist.

## Code

### 6. Names with typos

Rename, with the author's approval: `auxiliare` (`auxiliary`), `poligon` (`polygon`), which appears all over the code, and smaller ones, such as `leve` (`level`), `vertext` (`vertex`), `blenshapes` (`blendshapes`), `YEAT` (`YET`) and "Not founded!" ("Not found!").

### 7. Leftovers in the converter

In `OBJFilesCompactor`, when a whole folder is converted, the call that converts each file is inside `if is_debug:`, and it works only because the flag is on. The `_convert_obj_files_to_cmf` method is a copy that converts the other way and is not used. And a leftover message ("Enter in right one?") is printed in the conversion from CMF to OBJ.

### 8. `get_destiny_next_level_data`, unused

In `NextSubdivisionLevelIndicesGenerator`, this method uses attributes and methods that the class does not have, and nothing calls it. It seems to have been copied from another class.

### 9. `FilesLevelMatcher.py`, an abandoned beginning

It is a first, unfinished attempt, which matched the faces of one level with those of the next. Nothing uses this file, and the reason it was abandoned is not known. It remains to decide whether it goes away.

### 10. The inches script

In `scale_and_rotate`, the input folder and the offset of 0.028 in Z are fixed in the code. `trimesh` is imported without being used and, since it is not installed in the project's environment, the script stops at that import. The modules import each other without the package path, so the script runs only from its own folder. It remains to decide whether it stays as it is, gets parameters or goes away.

## Documentation

### 11. License

If the repository becomes public, it needs a license.
