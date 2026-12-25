from functions.utils.utils import FilePath
from config import MAX_CHARS


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Get the content of an specific file, if the content is over 10000 chars it is going to truncate the content",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the desire file that we need to get the content",
                },
            },
            "required":["file_path"]
        },
    },
}
def get_file_content(working_directory: str, file_path: str) -> str:

    try:
        path_object = FilePath(working_directory, file_path)
            
        is_permitted_file = path_object.is_permitted_dir()
        if not is_permitted_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        is_file = path_object.is_file()
        if not is_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(path_object.get_target_dir(),"r") as f:
            file_content_string = f.read(MAX_CHARS) 
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return f"Error: {e}"