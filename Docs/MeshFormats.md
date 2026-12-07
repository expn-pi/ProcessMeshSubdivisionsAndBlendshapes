# Mesh formats

The project works with two formats: OBJ and CMF, a binary format created here.

## The role of each

- CMF keeps the meshes in less space, both for the work and for the backups, and it is faster to read. With the coverall at its sixth subdivision level, the CMF file has 34 MB and is read in 1.9 s, while the OBJ file has 96 MB and is read in 3.0 s.
- OBJ is the practical format: it serves quick tests and generating the desired output directly.
- The main process must read and write both formats. Today, it reads and writes only OBJ (see `Pending.md`).

## What each keeps

- Today, both keep only the positions of the vertices and the vertices of each face. When reading an OBJ file, the project ignores the UVs and the normals, and the OBJ files it writes have no UVs, normals or materials.
- Normals do not matter, since they are lost in the work with ZBrush.
- UVs matter, and their absence is a problem (see `Pending.md`).
- CMF stores the positions with 32 bits, which, in meters, gives differences of tenths of a micrometer.
