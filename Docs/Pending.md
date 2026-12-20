# Pending items

Updated on 2026-12-20.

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

### 5. A single level

The projection needs at least one level above the first. With a single level, as when bringing only the blend shapes to a destination mesh with no subdivision levels, it stops with Python's error: there is no level to generate, and the projector of the destination mesh is never created. The vertex map of the first level is already computed, and a possible way out is to use it directly in this case.

## Code

### 6. Missing input folders

When the input folder does not exist, the three tools stop without processing anything, but in different ways: the transform creates the folder and warns that it is empty (see `Transform.md`), the converter shows a message of its own and the projection shows Python's error. It remains to decide whether the converter and the projection should also create the folder and give the same warning.

### 7. The author's line breaks and method splits

In commit `3698356`, the author adjusted the line breaks and split some long methods. Those changes are still to be studied: to review them, to turn what they show into rules in the Code style section of `CLAUDE.md`, and to fix the other places in the code that have the same problems.

## Publication

The steps to make the repository public and what comes right after it, in this order.

### 8. Code review

A general review of the code before it becomes public, to remove what looks careless: semicolons at the end of lines, extra spaces on blank lines and at the end of lines, lines longer than 72 characters, f-strings and commented-out code. It can be done together with item 7.

### 9. Visibility

The repository changed to public.

### 10. After the publication

The 1280 × 640 version of the main image as the Social preview, and the repository pinned on the profile. GitHub only accepts a Social preview image on a private repository that has already had one, so it can only go in after the publication. That image stays out of the repository, because it is uploaded in GitHub's settings.
