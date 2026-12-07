# ProcessMeshSubdivisionsAndBlendshapes

Python tools for ZBrush meshes with subdivision levels and blend shapes.

A mesh sculpted in ZBrush, with its subdivision levels and blend shapes, can have a part of it removed without losing the blend shapes and the subdivision levels. The main tool brings the detail sculpted on the highest level, and the blend shapes, to the derived mesh, with no need to sculpt it all again. It was born for the clothes of PANTHEON, a 3D avatar app published on Google Play, but it is not limited to clothes.

> **Status:** it works when the derived mesh is a subset of the original mesh. The UVs are lost, only quad meshes are accepted and, for now, the project runs only on Windows.

## How it works

The projection takes three meshes: the original at the first subdivision level, the original at the highest level and the derived mesh at the first level. It returns the derived mesh at the highest level, with the detail of the original. With a blend shapes folder, it does the same for each of them.

The two meshes are matched only on the first level, by the positions of the vertices. From there up, the projection follows the order in which ZBrush numbers the vertices and the faces at each subdivision, with no need to search positions on the high levels, which may have millions of vertices.

The derived mesh may have fewer faces, vertices in another order (for example, after going through 3ds Max) and welded seams.

The meshes can be kept in CMF, a binary format of the project, about 3 times smaller than OBJ and faster to read. A converter takes the meshes from one format to the other.

### Example

| | |
|---|---|
| **Original** | A coverall with 1,028 faces on the first level and 1,052,672 on the sixth, plus 27 blend shapes |
| **Derived mesh** | A cut of the coverall, with 724 of the 1,028 faces, exported from 3ds Max |
| **Result** | The cut on the sixth level, with 741,376 faces and the detail of the coverall, plus the 27 blend shapes |

## Features

- [x] Projection of the highest subdivision level to a derived mesh that is a subset of the original
- [x] Projection of all the blend shapes in a folder
- [x] Derived meshes with fewer faces, vertices in another order and welded seams
- [x] Converter between OBJ and CMF, for one file or a whole folder
- [x] Script that converts meshes from inches to meters
- [ ] OBJ and CMF in the main process
- [ ] UVs
- [ ] Systems other than Windows

## Built with

- Python, with SciPy to search the vertices by position
- Meshes exported from ZBrush and 3ds Max

## Running

Requirements: Windows and Python 3 with SciPy.

1. Clone the repository.
2. Create the `files/` folder at the project root and put in it, as OBJ files, the original mesh at the first and at the highest subdivision levels, and the derived mesh at the first level.
3. For the blend shapes, put their OBJ files in `files/<folder>/Origin` and create the `files/<folder>/Destiny` folder, which receives the results.
4. In `src/projectFilesRoot.py`, set the file names, without the extension, and the name of the blend shapes folder.
5. Run `src/projectFilesRoot.py` with both the project root and the `src` folder on the Python path (see `Docs/Pending.md`, item 9).

To convert between OBJ and CMF, set and run `src/compact_files.py` the same way.

## Project structure

```
src/                            code; the entry scripts run from here
  projectFilesRoot.py           entry script of the projection
  compact_files.py              entry script of the OBJ-CMF conversion
  fast_tests.py                 quick test of OBJ loading
  subdivision_levels_matching/  projection: levels, vertex maps, reading and writing
  match_3d_data/                matching of the first level
  auxiliare/                    OBJ-CMF converter and file paths
  scale_and_rotate/             inches-to-meters script
Docs/                           design decisions by area
files/                          meshes, out of Git, created by whoever uses the project
```

## Class diagram

How the classes connect. Solid arrows are associations (the class keeps the other in a field), and dashed arrows are dependencies (it only uses the other).

```mermaid
classDiagram
    class AuxMapLevels {
        <<static>>
    }

    ProjectSubdivisionLevelsAndBlendshapes --> ObjDataManager
    ProjectSubdivisionLevelsAndBlendshapes --> MatchObjData
    ProjectSubdivisionLevelsAndBlendshapes --> NextSubdivisionLevelIndicesGenerator
    ProjectSubdivisionLevelsAndBlendshapes ..> SubdivisionLevelVerticesMapExtractor
    ProjectSubdivisionLevelsAndBlendshapes ..> ProjectSubmeshToNextSubdivision

    MatchObjData ..> ObjPoligonsMatching
    MatchObjData ..> ObjDataManager

    NextSubdivisionLevelIndicesGenerator --> ObjDataManager
    NextSubdivisionLevelIndicesGenerator --> NextLevelPoligonGenerator
    NextSubdivisionLevelIndicesGenerator ..> AuxMapLevels

    SubdivisionLevelVerticesMapExtractor --> NextSubdivisionLevelIndicesGenerator
    SubdivisionLevelVerticesMapExtractor --> MatchObjData

    ProjectSubmeshToNextSubdivision ..> NextSubdivisionLevelIndicesGenerator
    ProjectSubmeshToNextSubdivision ..> ObjDataManager

    OBJFilesCompactor --> PathsManager
    OBJFilesCompactor ..> ObjDataManager

    ProcessObjFiles --> ObjFileProcessor
```

## Author

Elias Ximenes do Prado Neto (EXPN)
