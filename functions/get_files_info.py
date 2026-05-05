import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        # get absolute path of the wd
        abs_path = os.path.abspath(working_directory)

        # link up the directory with the wd path
        target_dir = os.path.normpath(os.path.join(abs_path, directory))

        # evaluate whether the specified directory is within the working directory
        within_wd = os.path.commonpath([abs_path, target_dir]) == abs_path

        # it should be within the working directory:
        if not within_wd: 
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # it should itself be a directory
        if not os.path.isdir(target_dir): return f'Error: "{directory}" is not a directory'

        # then look inside
        children = os.listdir(target_dir)
        result = ""
        for child in children:
            child_path = os.path.join(target_dir, child)
            result += f"  - {child}: file_size={os.path.getsize(child_path)}, is_dir={os.path.isdir(child_path)}\n"
        return result
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)