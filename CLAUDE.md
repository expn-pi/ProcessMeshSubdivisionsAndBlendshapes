# ProcessMeshSubdivisionsAndBlendshapes

Starting point for Claude to work on this project. The details are in `Docs/`.

## The project

- Python tools for OBJ meshes exported from ZBrush. The main one generates the highest subdivision level of a destination mesh, with the detail sculpted on the original. It also brings the original's blend shapes to the destination mesh.
- The project was born for the clothes of PANTHEON, a 3D avatar app published on Google Play, but its use is not limited to clothes. A mesh is sculpted once, with its blend shapes, and the project carries that work over to destination meshes made from it, such as only the pants of a coverall, without sculpting it all again.
- For now, the destination mesh must be a subset of the original: every vertex and every face of its first level must exist, in the same position, on the first level of the original. Within that, the order of the vertices and faces and which faces remain may change, and the destination mesh may come with seams already closed, where the original has overlapping vertices.
- The first levels of the two meshes are matched by the positions of the vertices. From there up, the project follows the order in which ZBrush numbers the vertices and the faces at each subdivision, with no need to search positions.
- It works only with quads, and it writes only the vertices and the faces: UVs, normals and materials are left out.
- There are also a converter between OBJ and CMF, a compact binary format of this project, and a tool that scales, rotates and moves meshes without changing the numbering of their vertices, so that the levels and the blend shapes stay compatible.
- This project's GitHub repository is being prepared to become public, following the steps in the Publication section of `Docs/Pending.md`. It keeps only what is essential: the code, the documentation, the license and an example to run. The other meshes stay out of Git, in `files/`, at the project root, where the code looks for them.

## Glossary

Terms used in the conversations and in the documentation. In Portuguese, translate them directly.

- **Original mesh:** the mesh sculpted in ZBrush, with its subdivision levels and its blend shapes. In the code, `origin`.
- **Destination mesh:** the mesh made from a part of the original, at the first level, which receives the detail of the highest level and the blend shapes. In the code, `destiny`.
- **Overlapping vertices:** different vertices at the same position, within the distance used by the matching.
- **Close:** to join into a single vertex each group of overlapping vertices that lie on edges of only one polygon. The mesh ends up with fewer vertices. Vertices that only end up at the same position are not closed.

## Working with the author (read first)

- Reply in Brazilian Portuguese. Everything written to the project is in English: code, identifiers, comments, documentation, commit messages and any other text.
- Use the English names of the tools' windows, panels and menus (PyCharm, TortoiseGit, GitHub, ZBrush), never translated.
- Write plain Portuguese and avoid excessive anglicisms. Keep in English only names (classes, methods, panels) and well-established terms such as commit or push.
- The author leads the conversation. Answer what was asked and do not propose next steps unless asked. Scope warnings (below) are the exception.
- Explain and instruct in small steps, one at a time. Avoid long answers that cover many topics, and never fill the screen with instructions.
- The author knows this code, 3D modeling and ZBrush well. Explain only what is new to him, or when he asks. After changing code, say briefly what was done and why, so that he keeps his command of the code.
- In any evaluation, say what could not be evaluated, instead of guessing.
- When unsure how a tool behaves, research before instructing, and say what is confirmed and what is a guess.
- Do not assume: ask the author what will be done, how and why. Files he has not pointed out are not part of the task, even when they seem related to it.
- When showing only part of a file, say whether its imports change.
- Do not repeat reminders the author already knows.
- Names and structure change often: re-read the current code instead of trusting earlier names, including the ones in this file.
- The project's decisions live only in this file and in `Docs/`. If Claude's memory disagrees with them, they win.
- One topic per conversation. When asked what changes in this file, reply with only the changed parts.

## Changing the repository

- Edit files, commit, push or open pull requests only with the author's permission, given in the same message. Claude may ask for that permission when it saves a lot of work.
- Work through pull requests, from a separate clone of the GitHub repository, never in the author's working folder. Reading his folder is fine, to see his current work or its git state; writing to it is not.
- When reading the git state of the author's folder, use `git --no-optional-locks`, so that git does not leave behind an `index.lock` that would lock TortoiseGit. In his folder, the files have CRLF line endings, while the repository stores LF, and Claude's git may show that difference as changes.
- Before a task starts, the author's own work must be committed and pushed to GitHub, so that Claude's changes never mix with his.
- A single pull request per conversation, with one commit per change, so that a change can be dropped before the merge. The pull request is opened with the first commit, and each later commit is pushed to it.
- Documentation changes go in the last commit. Before writing them, Claude shows the author their Portuguese version, one part at a time.
- To test before the merge, the author switches his working folder to the pull request branch in TortoiseGit (Fetch, then Switch/Checkout) and runs the entry scripts.
- The author merges with Squash and merge, so each pull request becomes a single commit on `main`, whose message is the pull request title and description, a repository setting. Then he brings the result to his folder with a Pull in TortoiseGit.
- In Claude's sessions, GitHub answers only its REST API: `gh auth status` reports the token as invalid, and `gh pr create`, which uses GraphQL, fails. Pull requests are opened, read and updated through `gh api repos/<owner>/<repo>/pulls`.
- `.gitignore` ignores everything except the folders and the `.py` files. Any other essential file is added as an exception, by name or by folder, in the same commit that creates it.
- The meshes stay out of the repository, test meshes included, unless the author asks otherwise. The exception is the example to run: the hammer, at the first and the fourth levels, and its shaft, at the first level, in `files/`.
- Warn the author before any file of 1 MB or more goes into a commit. The repository must stay small, and a file that went into a commit only leaves the history if the history is rewritten.

## Commit messages

- In English, in the past tense and usually in the passive voice ("was added", "was renamed").
- The title is one sentence with the main change, under 72 characters. Then come a blank line and a hierarchical list: `-` for the top items, `--` and `---` for the sub-items.
- One item per area, saying what each part does and the important decisions, not method by method: the code shows the rest.
- Each item stays on one line, never wrapped by hand.
- No pending lists in the messages; they go in `Docs/Pending.md`.
- Pull request titles and descriptions follow the same format. The description becomes the message of the squash commit, so it covers every commit of the pull request.
- Claude's commits and pull requests end with the attribution lines that the Claude app asks for.

## Scope and simplicity

- Warn the author, even unasked, when something could be done more simply than the direction being taken. Also flag appealing extras with a high implementation cost.
- Simpler never means hacks, unless the author chooses a temporary solution, which is then recorded in `Docs/Pending.md`, to be fixed as soon as possible. Judge maintainability over at least the medium term: putting each piece of code where it belongs is worth the time, because hacks make the code hard to extend and bugs hard to find.

## Engineering principles

- The code written before these rules has many exceptions to them. Point them out when they matter to the task, but do not fix them unless asked.
- Maintainability over performance. Low coupling: the classes have few links between them, so that the class diagram stays readable. High cohesion: each class owns its domain and its rules.
- In code and design proposals, organization comes before convenience.
- Methods trust each other: each assumes the others did their part. Avoid defensive checks inside methods, since they hide errors. Explicit, loud checks are used sparingly, in vulnerable or confusing spots.
- A class's methods may have an implicit order of use; do not add handling for misuse.
- Derived data, such as flags, is computed right after the processing that produces it and kept in sync, instead of being computed when it is requested.
- Each class keeps control of its own data and does the work on it: it is told to compute, and its results are collected through its getters.
- Prefer plain helper classes, held as members and built with constructor parameters.
- Stateless helpers are classes with static methods only, with the `Aux` prefix, such as `AuxMapLevels`.
- The same method name in different classes is welcome. For example, every method along a path that carries data down a hierarchy can share the name.
- No method chaining or fluent interfaces.
- Suggestions are small and testable.
- The author renames and refactors at every small change, and tests the implementations often.

## Code style

- What most of the existing code does is the rule; what only a few places do is a mistake to fix. When in doubt, ask.
- PEP 8 naming: `snake_case` for files, functions and variables, `PascalCase` for classes, and a leading `_` for private members.
- One class per file, with the file named after the class, in `snake_case`.
- `self.` on every member access; static members go through the class name.
- No properties: getters and setters are methods (`get_vertices()`, `set_external_data()`).
- Booleans start with `is`, negations included (`is_valid`, `is_not_none`).
- Blend shape is two words, as in the documentation of Unity and Maya, so identifiers use `blend_shapes`. Only the names of the repository and of the environment write `Blendshapes`.
- Imports: one per line, always absolute. Standard library modules are imported whole (`import os`), and classes, from scipy or from the project, with `from module import Name`.
  - The libraries come first and the project after them, with a blank line between the two. In each part, the imports are in ascending order of length, and the broken ones come after the single-line ones.
  - The single-line imports stay together, unless the subject changes a lot; when in doubt, they stay together. Each broken import has a blank line before and after it.
  - An import that passes the limit is broken like any other line: as many times as it needs to fit, following the order of its break points, each new line one level deeper. The first break is before `import` (`from package.module\`, then `import Name`). If it still does not fit, it is also broken after the package, and the import takes three lines. On the first line of a file, the first break is the one after the package (`from package.\`, then `module import Name`), because PyCharm's indicator of errors and warnings covers the end of that line.
- Vertical code: it grows downward, not sideways.
  - No inline conditionals (one-line `if`, conditional expressions) or several statements per line.
  - A blank line separates statements. It also comes after the header of each block (such as `class`, `def`, `if`, `else` and `for`) and before `else` and `elif`. The author sometimes groups two or three closely related statements, or leaves out the blank line before an `else` where the code is clear without it. Those places stay as he left them, but new code follows the rule.
  - The exception is a broken signature: no blank line comes after its `):`, which already separates the body.
  - Two blank lines never come in a row, not even in the entry scripts. Between the imports and the class there is also a single one, although PEP 8 asks for two.
  - Conditions go into named booleans before the `if` (`is_valid = levels is not None`, then `if is_valid:`).
  - When an `if` returns and the other outcome is also a return, that return goes in an `else`, not after the `if`.
  - Object constructions, calls and members of other objects go into named temporaries before being used in another expression: an argument, an index or a concatenation. Simple literals, `self.` members, and module or class names may go directly.
- Strings are joined with `+`; no f-strings.
- Single quotes for codes (dictionary keys, file modes, `struct` formats and the tokens searched in the files, such as `'v '`), and double quotes for text.
- File paths are built with `/`, which Windows also accepts, so that the project runs on any system. `os.path.join` was rejected: it would make the code confusing, with no gain to make up for it.
- Files are opened with `open()` and closed with `close()`. `with` was rejected.
- Few comments. Section comments group the methods by subject and have a blank line before and after them. The spaces after the `#` mark the level: 1 on the first level and 3, 7 and 11 on the next ones, so that, from the second level on, the text starts at the Tab columns.
- A method that prints debug messages starts with a local `is_debug = False`, and its `print` calls go inside `if is_debug:`, so that the messages of each method can be turned on alone. In `Projection`, the methods that show the progress of the slow steps keep `is_debug = True`.
- Comments and the labels of debug messages start in lowercase. The labels are plain words or names from the code itself, such as those of methods, and never camelCase.
- No commented-out code. The exception is the commented call in `compact_files.py`, kept as an example.
- Follow this style in every detail when suggesting code; when in doubt, mirror the existing files.

### Line breaks

- Lines have at most 59 characters, so that they fit the author's screen in PyCharm without scrolling sideways.
- The last line of a method's signature, the one that ends with `:`, has at most 56 characters, so that the three dots PyCharm shows when the method is folded still fit within the limit. A signature is broken only when it passes 56, and the lines of its parameters follow the limit of 59.
- A line is broken only when it passes the limit. The limit comes first: the line is broken at as many points as it needs to fit. The points follow this order, used as early as possible, so that the last line stays whole:
  1. after the `=` of an assignment, the `return` or the `in` of a `for`, with `\`;
  2. at each `.` of the access path, with `.\` at the end of the line, up to the called method;
  3. after the `(`, only if the call still does not fit.
- The `\` comes right after the last character, with no space before it: `=\`, `+\`, `.\`.
- Never break after `self.`: its members are local, and the gain would be tiny next to the cost in reading.
- After a broken `(`, the arguments or parameters go on the next line, one level deeper, and the `)` closes on a line of its own, at the level where the call started; in a signature, the closing line is `):`. Inside the parentheses, the breaks need no `\`.
- Arguments and parameters go grouped, as many as fit in each line, or one per line when that makes something complicated easier to read. The same goes for the parts of a broken string concatenation. In a broken concatenation, the name of a method or of a class stays whole inside one string, so that a search finds it.
- Markdown and text files (`CLAUDE.md`, `Docs/`, `README.md`): one line per paragraph or list item, never wrapped by hand.

Example, from the code:

```python
next_level_vertices_map =\
    vertices_map_extractor.\
        get_destiny_next_level_vertices_map()
```

## Author's environment

- Windows and PyCharm, with Python 3.14 in the `process_mesh_subdivisions_and_blendshapes` environment, from Miniconda, used directly as PyCharm's interpreter. It is kept reasonably up to date, like that of PANTHEONServer, the author's other Python project.
- Packages are installed with conda, from the Anaconda Prompt, into the project's environment; the author avoids pip. When the dependencies change, Claude gives the conda command, after checking that the channel has the package for the project's Python.
- Git through TortoiseGit, on `main`. Claude's work arrives as pull requests.
- The meshes come from ZBrush and other 3D programs, in meters.
- Tests are manual: the author sets the parameters in the entry scripts (`project_files_root.py`, `compact_files.py` and `transform_files.py`) and runs them from the IDE. There are no automated tests.
- The external dependency is `scipy`.

## Documentation

Each area's decisions, with their reasons and the alternatives already rejected, live in `Docs/`. Before proposing a change in an area, read its file, and do not propose a rejected alternative again without a new reason.

| File | Content |
|---|---|
| `Docs/Projection.md` | Carrying the highest level and the blend shapes over to the destination mesh: the subdivision order of ZBrush, on which everything depends, the matching of the first level, the subset requirement, the overlapping vertices and the limitations |
| `Docs/MeshFormats.md` | The OBJ and CMF formats: the role of each, what each keeps, and the decisions about normals and UVs |
| `Docs/Transform.md` | The tool that scales, rotates and moves meshes: why it exists, what it keeps, the order of the operations, the input, the output and the limitations |
| `Docs/Pending.md` | Known problems and tasks waiting to be done |

## Project layout

| Path | Content |
|---|---|
| `src/` | The code. The entry scripts run from here |
| `src/project_files_root.py` | Entry script of the projection of the highest level and the blend shapes, with its parameters |
| `src/compact_files.py` | Entry script of the conversion between OBJ and CMF |
| `src/transform_files.py` | Entry script of the transform, with its parameters |
| `src/fast_tests.py` | Quick test of OBJ loading |
| `src/subdivision_levels_matching/` | The projection: the indices of each subdivision level, the vertex maps and the reading and writing of the meshes |
| `src/match_3d_data/` | The matching of the two meshes on the first level |
| `src/auxiliary/` | The converter between OBJ and CMF, and the file paths |
| `src/transform/` | The tool that scales, rotates and moves meshes, without changing the numbering of their vertices |
| `files/` | The meshes, out of Git, except the example to run. The blend shapes go in `files/<folder>/Origin`, and the results in `files/<folder>/Destiny`. The results of the transform go to a `Transformed` subfolder of the folder of each file |
| `Docs/` | Each area's decisions (see Documentation) |
| `README.md` | The project's overview, its page on GitHub |

For the classes in each folder, read the code.

## Maintaining this file

- This file holds only what every conversation needs and cannot learn from the code: how to work with the author, rules, conventions and environment.
- Its rules are this project's own and evolve apart from those of the author's other projects. The author decides what each project brings from the others, by sending their files or giving temporary access to their folders.
- An area's decisions, with their reasons and the rejected alternatives, go in its file in `Docs/`. A new area gets a new file, listed in Documentation.
- The documentation records what is being done and why; it is not a diary. Tests and results go in only as far as they help to understand the task.
- What the code shows (class roles, members, call order) is described neither here nor in `Docs/`: read the code.
- When a decision changes, rewrite or remove the text it replaces instead of adding to it.
- The repository will become public: keep personal matters out of this file and `Docs/`.
