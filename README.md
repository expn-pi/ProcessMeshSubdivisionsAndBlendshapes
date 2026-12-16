# ProcessMeshSubdivisionsAndBlendshapes

Python tools for ZBrush meshes with subdivision levels and blend shapes.

A mesh sculpted in ZBrush, with its subdivision levels and blend shapes, can have a part of it removed without losing the blend shapes and the subdivision levels. The main tool brings the detail sculpted on the highest level, and the blend shapes, to the destination mesh, the part that was kept, with no need to sculpt it all again. It was born for the clothes of the 3D avatars of the [PANTHEON System](https://github.com/expn-pi/PANTHEON), which has an [app on Google Play](https://play.google.com/store/apps/details?id=com.arm_i.pantheon), but it is not limited to making clothes. The original mesh can be any model in OBJ, at two different subdivision levels, as long as the higher one was generated from the lower one by the subdivision method of the tested versions of ZBrush. Besides the highest level, the main tool brings to the destination mesh other meshes with the same vertex sequence as that level, such as the blend shapes.

> **Status:** it works when the destination mesh is a subset of the original mesh. The UVs are lost and only quad meshes are accepted.

## How it works

The projection takes three meshes: the original at the first subdivision level, the original at the highest level and the destination mesh at the first level. It returns the destination mesh at the highest level, with the detail of the original. With a blend shapes folder, it does the same for each of them. Here, the first level and the highest level are the two levels used, which do not have to be the first and the last levels of the model.

The two meshes are matched only on the first level, by the positions of the vertices. From there up, the projection follows the order in which ZBrush numbers the vertices and the faces at each subdivision, with no need to search positions on the high levels, which may have millions of vertices.

The destination mesh may have fewer faces, vertices in another order (for example, after going through another 3D program) and seams already closed.

The meshes can be kept in CMF, a binary format of the project, about 3 times smaller than OBJ and faster to read. A converter takes the meshes from one format to the other.

The transform tool scales, rotates and moves meshes without changing the numbering of their vertices. Applied with the same values to the levels and the blend shapes of a mesh, it keeps them compatible, for example when changing the unit of measure.

### Example

| | |
|---|---|
| **Original** | A coverall with 1,028 faces on the first level and 1,052,672 on the sixth, plus 27 blend shapes |
| **Destination mesh** | A cut of the coverall, with 724 of the 1,028 faces |
| **Result** | The cut on the sixth level, with 741,376 faces and the detail of the coverall, plus the 27 blend shapes |

## Features

- [x] Projection of the highest subdivision level to a destination mesh that is a subset of the original
- [x] Projection of all the blend shapes in a folder
- [x] Destination meshes with fewer faces, vertices in another order and seams already closed
- [x] Converter between OBJ and CMF, for one file or a whole folder
- [x] Tool that scales, rotates and moves meshes without changing the numbering of their vertices, for one file or a whole folder
- [x] Runs on Windows and Linux
- [ ] OBJ and CMF in the main process
- [ ] UVs

## Built with

- Python, with SciPy to search the vertices by position

## Running

Requirements: Python 3 with SciPy. The project was tested with Python 3.14 and SciPy 1.18.1, and with OBJ files exported from ZBrush 2021 and 2023.1.2.

With conda, an environment with Python and SciPy can be created with the command below, where `<environment>` is the name of your choice:

```
conda create -n <environment> python=3.14 scipy
```

1. Clone the repository.
2. Put in the `files/` folder, at the project root, as OBJ files, the original mesh at the first and at the highest subdivision levels, and the destination mesh at the first level.
3. For the blend shapes, put their OBJ files in `files/<folder>/Origin`. The results go to `files/<folder>/Destiny`, which is created if it does not exist.
4. In `src/project_files_root.py`, set the file names, without the extension, and the name of the blend shapes folder.
5. Run `src/project_files_root.py`.

In ZBrush, each mesh is exported as OBJ at its current level: the original at the two levels, the destination mesh at the first level and each blend shape at the highest level. To bring the result back, the destination mesh is subdivided in ZBrush up to the highest level, and the generated OBJ is imported at that level. Each generated blend shape is imported into a new layer, in Record mode.

To run the example that comes in `files/`, the hammer and its shaft, make `src/project_files_root.py` call `set_origin_subdivisions_files("Hammer_SD-01", "Hammer_SD-04")` and `run("HammerShaft_SD_1", "HammerShaft_SD_4")`, with no blend shapes folder. The result, `files/HammerShaft_SD_4.obj`, is the shaft at the fourth level, with the detail of the hammer.

To convert between OBJ and CMF, set and run `src/compact_files.py` the same way.

To scale, rotate or move meshes without changing the numbering of their vertices, set and run `src/transform_files.py` the same way:
- Set the scale, the rotation around Y, in degrees, and the offset, which are applied in this order. To change units, the script has the factors `inches_to_meters` and `meters_to_inches`.
- Call `transform` for each file, by its name without the extension, or for a folder of `files/`, as in `Coverall/Origin/*`.
- The results go, with the same names, to a `Transformed` subfolder of the folder of each file.
- If the input folder does not exist, the script creates it and stops, warning that it is empty.
- Use the same values for the levels and the blend shapes of a mesh, so that they stay compatible.

## Project structure

```
src/                            code; the entry scripts run from here
  project_files_root.py         entry script of the projection
  compact_files.py              entry script of the OBJ-CMF conversion
  transform_files.py            entry script of the transform
  fast_tests.py                 quick test of OBJ loading
  subdivision_levels_matching/  projection: levels, vertex maps, reading and writing
  match_3d_data/                matching of the first level
  auxiliary/                    OBJ-CMF converter and file paths
  transform/                    scale, rotation and offset of meshes, keeping the numbering
Docs/                           design decisions by area
files/                          meshes, out of Git, except the example: the hammer and its shaft
```

## Class diagram

The diagram below is drawn in Visual Paradigm and kept up to date with the code, to make the project easier to understand.

![Class diagram](images/ClassDiagram.png)

How the classes connect. Solid arrows are associations (the class keeps the other in a field), and dashed arrows are dependencies (it only uses the other).

```mermaid
classDiagram
    class AuxMapLevels {
        <<static>>
    }

    Projection --> ObjDataManager
    Projection --> MatchObjData
    Projection --> NextLevelIndicesGenerator
    Projection ..> VerticesMapExtractor
    Projection ..> DestinyProjector

    MatchObjData ..> ObjPolygonsMatching
    MatchObjData ..> ObjDataManager

    NextLevelIndicesGenerator ..> ObjDataManager
    NextLevelIndicesGenerator --> NextLevelPolygonGenerator
    NextLevelIndicesGenerator ..> AuxMapLevels

    VerticesMapExtractor --> NextLevelIndicesGenerator
    VerticesMapExtractor --> MatchObjData

    DestinyProjector ..> NextLevelIndicesGenerator
    DestinyProjector ..> ObjDataManager

    ObjFilesCompactor --> PathsManager
    ObjFilesCompactor ..> ObjDataManager

    ObjFilesTransformer --> PathsManager
    ObjFilesTransformer --> ObjVerticesTransformer
```

## License

This project is licensed under the MIT License; see [LICENSE](LICENSE) for details.

## Author

Elias Ximenes do Prado Neto (EXPN)
