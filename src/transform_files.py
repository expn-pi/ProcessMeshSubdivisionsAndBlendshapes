from transform.\
    obj_files_transformer import ObjFilesTransformer

inches_to_meters = 0.0254

meters_to_inches = 1 / inches_to_meters

transformer =\
    ObjFilesTransformer(
        scale=inches_to_meters, y_rotation=0,
        offset=[0, 0, 0]
    )

transformer.transform("Coverall_SD_01")

transformer.transform("Coverall_SD_06")

transformer.transform("Coverall/Origin/*")
