import os
import subprocess
from functions.utils.utils import FilePath


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Function that executes python code, it receive a file path and optionally arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path of the file that we are going to execute, it needs to be a python file",
                },
                "args": {
                    "type": "array[string]",
                    "description": "A list of arguments to execute the python code",
                },
            },
            "required":["file_path"]
        },
    },
}
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        path_object = FilePath(working_directory, file_path)
                        
        is_permitted_file = path_object.is_permitted_dir()
        if not is_permitted_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        elif not path_object.is_file():
            return f'Error: "{file_path}" does not exist or is not a regular file'

        elif path_object.get_target_dir()[-3:] != '.py':
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", path_object.get_target_dir()]

        if args:
            command.extend(args)

        process_result = subprocess.run(command, cwd=path_object.get_abs_working_dir(),text=True, timeout=30,capture_output=True)

        

        output:list[str] = []
        if process_result.returncode != 0:
            output.append(f"Process exited with code {process_result.returncode}")
        if not process_result.stdout and not process_result.stderr:
            output.append("No output produced")
        if process_result.stdout:
            output.append(f"STDOUT:\n{process_result.stdout}")
        if process_result.stderr:
            output.append(f"STDERR:\n{process_result.stderr}")
        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"