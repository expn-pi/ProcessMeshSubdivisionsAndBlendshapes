from transform.obj_files_transformer import ObjFilesTransformer


transformer = \
    ObjFilesTransformer(
        scale=0.0254, y_rotation=180, offset=[0, 0, 0.028]
    )

transformer.transform("Coverall_SD_01")

transformer.transform("Coverall_SD_06")

transformer.transform("Coverall/Origin/*")
