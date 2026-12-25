import os
from functions.utils.utils import FilePath


def create_data(file:str, target: str) -> dict[str,str|int|bool]:
    path = f"{target}/{file}"
    return {
        "name": file, 
        "file_size":os.path.getsize(path),
        "is_dir":os.path.isdir(path)
    }

#the idea here is that the llm can choose the directory, but the working_directory is something
#set by us, there we set what directory the llm can work with
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:

        fileCheck = FilePath(working_directory, directory)
        
        is_permitted_file = fileCheck.is_permitted_dir()
        if not is_permitted_file:
            return f'Error: Cannot list "{fileCheck.directory}" as it is outside the permitted working directory'

        if not fileCheck.is_directory():
            return f'Error: "{fileCheck.directory}" is not a directory'

        target_dir = fileCheck.get_target_dir()
        list_names = os.listdir(target_dir)
        data = [create_data(name, target_dir) for name in list_names]
        str_response = "".join(
                map(
                    lambda x:f"- {x['name']}: file_size={x['file_size']} bytes, is_dir={x['is_dir']}\n" ,
                    data
                )
            )
        return str_response
    except Exception as e:
        return f"Error: {e}"