from ProcessObjFiles import ProcessObjFiles

# base_path = r"D:\Projects\PANTHEON\PANTHERON_non_excential_assets\Meshes\ZBrushObj\FixingGenders"
base_path = r"D:\Projects\PANTHEON\PANTHERON_non_excential_assets\Meshes\ZBrushObj\FixingGenders\Bugged_1"

processor = ProcessObjFiles(base_path)
processor.find_obj_files()
processor.print_obj_files()
