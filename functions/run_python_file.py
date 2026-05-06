import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        # get absolute path of the wd
        abs_path = os.path.abspath(working_directory)

        # link up the file path with the wd path
        target_file = os.path.normpath(os.path.join(abs_path, file_path))

        # evaluate whether the specified directory is within the working directory
        within_wd = os.path.commonpath([abs_path, target_file]) == abs_path

        # it should be within the working directory:
        if not within_wd:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # time to fire
        command = ["python", target_file] 
        if args is not None:
            command.extend(args)
        completion = subprocess.run(command, 
                                    cwd=abs_path, 
                                    capture_output=True, 
                                    text=True, 
                                    timeout=30)
        output_string = ""
        if completion.returncode != 0:
            output_string += f"Process exited with code {completion.returncode}\n"

        if len(completion.stdout) + len(completion.stderr) == 0:
            output_string += "No output produced"
        else: 
            output_string += f"STDOUT: {completion.stdout}\n"
            output_string += f"STDERR: {completion.stderr}\n"

        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="checks if something is a python file and then runs it",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path, relative to the working directory"),
            "args": types.Schema(
                type=types.Type.STRING,
                description="optional additional argument or arguments for the given python file to be run, defaults to None"
            ),
        },
    ),
)