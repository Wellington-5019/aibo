import os
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        # get absolute path of the wd
        abs_path = os.path.abspath(working_directory)

        # link up the file path with the wd path
        target_file = os.path.normpath(os.path.join(abs_path, file_path))

        # evaluate whether the specified directory is within the working directory
        within_wd = os.path.commonpath([abs_path, target_file]) == abs_path

        # it should be within the working directory:
        if not within_wd: 
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'


        # should also be a file, not a directory this time
        if os.path.isdir(file_path): 
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        path_file_path = os.path.join(working_directory, file_path)
        with open(path_file_path) as f:
            result = f.read(10000)
            if f.read(1):
                result += f'[...File "{file_path}" truncated at 10000 characters]'
        return result
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="reads the contents of a given file, truncated at 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path, relative to the working directory",
            ),
        },
    ),
)
    