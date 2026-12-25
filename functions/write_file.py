import os
from functions.utils.utils import FilePath

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Function that write or overwrite in a file a given content",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path of the file that we are going to write",
                },
                "content": {
                    "type": "string",
                    "description": "the content that we are going to place in the file",
                },
            },
            "required":["file_path","content"]
        },
    },
}
def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        path_object = FilePath(working_directory, file_path)
                
        is_permitted_file = path_object.is_permitted_dir()
        if not is_permitted_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if path_object.is_directory():
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(path_object.get_target_dir()),exist_ok=True)

        with open(path_object.get_target_dir(),"w") as f:
            f.write(content)

        """
        It's important to return a success string so that our LLM knows that the action it took 
        actually worked. Feedback loops, feedback loops, feedback loops!
        """
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"