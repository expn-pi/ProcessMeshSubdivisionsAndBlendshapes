# Pending items

Updated on 2026-12-07.

## Environment

### 1. Migration to PyCharm

Move the project from Spyder, with Python 3.10, to PyCharm, with Python 3.14 in an Anaconda environment, like PANTHEONServer's. During the migration, check the imports, which today need both the project root and `src` on the Python path (see item 9).

## Mesh formats

### 2. Both formats in the main process

The main process must read and write OBJ and CMF (see `MeshFormats.md`). The idea is to choose the reader by the file extension and the output format by an option.

### 3. UVs

The UVs are lost in both formats and in the projection, and they matter. In ZBrush's OBJ files, the UVs have a numbering of their own, apart from that of the vertices, and the projection would have to carry them from one level to the next as well. It needs study before being implemented.

## Projection

### 4. The `is_to_weld` option has no effect

The welding always happens, with the option on or off (see `Projection.md`). It remains to decide whether the option leaves the code or starts working.

### 5. The sum of the welding changes the original's data

To average the welded vertices, the sum starts on the original's vertex itself, which is left changed. So running the projection twice with the same object gives a wrong result the second time: in a test with the ToWeld mesh, 7 of the 81 vertices came out different.

### 6. The `Destiny` folder must exist

The projection of the blend shapes writes to `files/<folder>/Destiny` without creating the folder, and stops with an error if it does not exist.

## Code

### 7. Names with typos

Rename, with the author's approval: `auxiliare` (`auxiliary`), `poligon` (`polygon`), which appears all over the code, and smaller ones, such as `leve` (`level`), `vertext` (`vertex`), `blenshapes` (`blendshapes`), `YEAT` (`YET`) and "Not founded!" ("Not found!").

### 8. Paths only for Windows

The file paths are built with `\`, so the project runs only on Windows. Replacing it with `/` solves it, since Windows also accepts `/`, and this applies to the parameters of the entry scripts too. `os.path.join` was rejected: it would make the code confusing, with no gain to make up for it.

### 9. Imports with and without the `src.` prefix

`project_submesh_to_next_subdivision.py` imports with the `src.` prefix, while the other modules import without it. So running the project needs both the root and the `src` folder on the Python path.

### 10. Leftovers in the converter

In `OBJFilesCompactor`, when a whole folder is converted, the call that converts each file is inside `if is_debug:`, and it works only because the flag is on. The `_convert_obj_files_to_cmf` method is a copy that converts the other way and is not used. And a leftover message ("Enter in right one?") is printed in the conversion from CMF to OBJ.

### 11. `get_destiny_next_level_data`, unused

In `NextSubdivisionLevelIndicesGenerator`, this method uses attributes and methods that the class does not have, and nothing calls it. It seems to have been copied from another class.

### 12. `FilesLevelMatcher.py`, an abandoned beginning

It is a first, unfinished attempt, which matched the faces of one level with those of the next. Nothing uses this file, and the reason it was abandoned is not known. It remains to decide whether it goes away.

### 13. The inches script

In `scale_and_rotate`, the input folder and the offset of 0.028 in Z are fixed in the code. `trimesh` is imported without being used. The modules import each other without the package path, so the script runs only from its own folder. It remains to decide whether it stays as it is, gets parameters or goes away.

## Documentation

### 14. License

If the repository becomes public, it needs a license.
