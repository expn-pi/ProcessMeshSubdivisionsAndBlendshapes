from subdivision_levels_matching.projection import Projection
    
import os

src_folder = os.path.dirname(__file__)
print("src_folder:\t" + src_folder)

project_root = os.path.dirname(src_folder)
print("subdivision_folder:\t" + project_root)

project = \
    Projection(
        project_root, blend_shapes_folder="Coverall"
    )


project.\
    set_origin_subdivisions_files(
        "Coverall_SD_01", "Coverall_SD_06"
    )


project.\
    run(
        "LongSleeveHighNeckShirt_SD_01",
        "LongSleeveHighNeckShirt_SD_06",
        is_to_weld=True
    )