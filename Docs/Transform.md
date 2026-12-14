# Transform

The tool scales, rotates and moves meshes without changing the numbering of their vertices. It exists because doing these operations in ZBrush tends to break the blend shapes. Here, the levels and the blend shapes of a mesh receive the same values and stay compatible.

## What changes

- Only the vertex lines are rewritten. Every other line is copied as it is: the faces, the UVs, the groups, the materials and the polypaint, which ZBrush keeps in `#MRGB` comments. So the numbering does not change.
- The operations are applied in this order: the scale, the rotation around Y and the offset. So the offset applies to the mesh already rotated.
- The rotation takes any angle, in degrees. Its sine and cosine are rounded to 15 decimal places, so that multiples of 90 degrees give exact values. For other angles, the difference is of the order of the float's precision.

## Input and output

- The input is a file, by its name without the extension, or a folder of `files/` ending in `*`, as in the converter between OBJ and CMF.
- The results go, with the same names, to a `Transformed` subfolder of the folder of each file. The originals stay intact, and the names of the blend shapes are kept.
- The search in a folder does not go into its subfolders, so running again does not transform the previous results.
- If the input folder does not exist, the process creates it and stops, warning that it was created and is empty. So it is ready for the meshes, and a wrong name does not go unnoticed.
- The `Transformed` subfolder is created when it does not exist.

## Limitations

- The rotation is only around Y.
- The normals are not rotated. None of the files used so far has normals, but if they ever do, they will have to rotate too.

## Rejected alternatives

- Writing to the same folder, with `_` before the name, as the inches script did: it changed the names of the blend shapes and mixed the results with the originals.
- Reading and writing through `ObjDataManager`: it writes only the vertices and the faces, and the result would lose the UVs and the polypaint.
- Keeping the folder and the values fixed in the code, as in the inches script: they served a single batch of meshes.
- Only stopping with an error, without creating the folder: whoever used the project for the first time would have to create the folders by hand.
- Creating the folder and going on without a warning: a wrong name would go unnoticed.
