# Pending items

Updated on 2026-12-14.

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

### 5. Missing input folders

When the input folder does not exist, the three tools stop without processing anything, but in different ways: the transform creates the folder and warns that it is empty (see `Transform.md`), the converter shows a message of its own and the projection shows Python's error. It remains to decide whether the converter and the projection should also create the folder and give the same warning.

## Publication

The steps to make the repository public, in this order.

### 6. License

The `LICENSE` file, with the MIT license, as in ThisIsLogic, and with its exception in `.gitignore`. And a license section in the README, with no trademark notice.

### 7. Images

In the `Images/` folder, as PNG files with a white background, each under 1 MB:
- the main image, with the original at the highest level, the cut at the first level and the cut at the highest level, already with the detail;
- some blend shapes of the result, side by side, in a still image;
- a diagram of ZBrush's numbering, with a subdivided quad and the order of the new vertices and faces.

### 8. Class diagram drawn by the author

Drawn in Visual Paradigm and shown in the README before the Mermaid version, as in ThisIsLogic.

### 9. Example to run

The hammer and its shaft, which together take less than 1 MB and are already in the history, go into the repository. The meshes rule in `CLAUDE.md` gets this exception.

### 10. README

- The tested versions and the conda command in the requirements.
- The images, the `Images/` folder in the folder tree and the license section.
- The link to PANTHEON on Google Play.
- The description of the tools, which today appear only in the features list and in the instructions to run them, without saying what they are for.

### 11. GitHub

The description and the Topics in About, the main image as the Social preview and the repository pinned on the profile. Last, the visibility changed to public.
