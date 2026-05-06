import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        # get absolute path of the wd
        abs_path = os.path.abspath(working_directory)

        # link up the file path with the wd path
        target_file = os.path.normpath(os.path.join(abs_path, file_path))

        # evaluate whether the specified directory is within the working directory
        within_wd = os.path.commonpath([abs_path, target_file]) == abs_path

        # it should be within the working directory:
        if not within_wd: 
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # it should itself not be a directory
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent = os.path.dirname(target_file)

        os.makedirs(parent, exist_ok=True)
        with open(target_file, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="checks if something is a file and then overwrites it with the given content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path, relative to the working directory"),
            "content": types.Schema(
                type=types.Type.STRING,
                description="string that is written onto the given file"
            ),
        },
    ),
)