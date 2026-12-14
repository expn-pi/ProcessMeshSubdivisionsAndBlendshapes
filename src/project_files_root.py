from subdivision_levels_matching.project_subdivision_levels_and_blendshapes\
    import ProjectSubdivisionLevelsAndBlendshapes
    
import os

src_folder = os.path.dirname(__file__)
print("src_folder:\t" + src_folder);

project_root = os.path.dirname(src_folder)
print("subdivision_folder:\t" + project_root);

project = \
    ProjectSubdivisionLevelsAndBlendshapes(
        project_root, blend_shapes_folder="Coverall"
    )

blendshapes_path = []


project.\
    set_origin_subdivisions_files(
        "Coverall_SD_01", "Coverall_SD_06"
    )


project.\
    run("Switch_SD_1", "Switch_SD_6", is_to_weld=True)