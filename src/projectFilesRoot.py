from subdivision_levels_matching.project_subdivision_levels_and_blendshapes\
    import ProjectSubdivisionLevelsAndBlendshapes
    
import os

src_folder = os.path.dirname(__file__)
print("src_folder:\t" + src_folder);

project_root = os.path.dirname(src_folder)
print("subdivision_folder:\t" + project_root);

project = \
    ProjectSubdivisionLevelsAndBlendshapes(
        project_root # , blend_shapes_folder="Coverall"
    )

blenshapes_path = []


project.\
    set_origin_subdivisions_files(
        "ToWeld_SD_01", "ToWeld_SD_03"
    )


project.\
    run("Welded_SD_01", "Welded_SD_03", is_to_weld=True)