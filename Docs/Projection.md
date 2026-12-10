# Projection

The projection generates the highest subdivision level of a destination mesh from three meshes: the original at the first level, the original at the highest level and the destination mesh at the first level. With a blend shapes folder, it does the same for each blend shape of the original.

## ZBrush's subdivision order

Everything depends on the order in which ZBrush numbers the vertices and the faces when it subdivides:
- The vertices of the previous level keep their indices, and the new ones come after them. The new ones are created face by face, in the order of the faces: first the points of the face's edges that do not exist yet, in the order of the edges, then the point at the center of the face.
- Each face becomes four, which take its place, in the order of the faces. The new face number i of that group keeps, at position i, the corner i of the original face.

With this, the numbering of any level can be computed from the first level alone. The two meshes are matched only once, on the first level, and the matching holds for all the other levels, with no position search.

The code reproduces this order exactly: the faces it generates are identical to those exported by ZBrush. This was checked from the first to the fourth level on the Hammer test mesh, and from the first to the third on the coverall.

## Matching the first level

- Each vertex of the destination mesh looks for the vertices of the original within a distance of 0.0001 (0.1 mm, in meters).
- Each face of the destination mesh is looked for among the faces of the original that have those vertices. Since the face may start at another corner, the matching keeps, for each corner of the face of the destination mesh, the position of the matching corner in the face of the original. That correspondence also holds for the faces generated on the following levels, because each new face keeps its corners at the same positions.
- If a vertex or a face is not found, the process stops with an error. Another error appears when, on a following level, the vertex map does not agree with that of the previous level.

## The subset requirement

- For now, the destination mesh must be a subset of the original: every vertex and every face of its first level must exist, in the same position, on the first level of the original.
- What may change: the order of the vertices and faces (for example, after going through another exporter), which faces remain, and the corner where each face starts. The destination mesh may also come with seams already closed, where the original has overlapping vertices.
- What may not: new vertices or faces, or moved vertices.

## Overlapping vertices

- The radius search of the matching finds every vertex of the original within the distance. So a vertex of the destination mesh at a place where the original has overlapping vertices finds all of them, and its position at the highest level is the average of their positions.
- Where the original has no overlapping vertices, each vertex of the destination mesh finds a single vertex of the original and copies its position exactly. So "opening" the destination mesh, by splitting vertices, as some programs do, or taking several parts of the same original does not change the shape. In the tests, the vertices of an opening stayed together on every level, and two parts of the same original matched exactly along the cut.
- Where the destination mesh comes closed over overlapping vertices, the whole seam goes to the average: every vertex along it, including those created by the subdivision, gets the average of the two sides of the original.
- Where the destination mesh keeps the overlapping vertices apart, only those of the first level go to the average. The vertices created along the opening keep, each one, its own position (see `Pending.md`).
- The `is_to_weld` option has no effect. It will turn on the closing of the destination mesh (see `Pending.md`).

## The levels

- The number of subdivisions comes from the ratio between the number of faces of the highest level and that of the first level of the original. Since each subdivision multiplies the faces by 4, that ratio must be a power of 4. If it is not, the process warns and does not run.

## The blend shapes

- With a blend shapes folder, each OBJ file in `files/<folder>/Origin` is projected and written with the same name in `files/<folder>/Destiny`, which is created if it does not exist.
- Each blend shape is the original at the highest level, deformed, and must have the same vertex numbering, as in an export from ZBrush.

## Limitations

- It works only with quads: the tables that build the four new faces of each face assume four corners.
- It writes only the vertices and the faces (see `MeshFormats.md`).

## Rejected alternatives

- Matching each vertex with the nearest vertex: it was replaced by the radius search, which returns every vertex of the original at that position. Closed seams need all of them, and the nearest-vertex search returns only one.
