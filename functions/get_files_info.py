import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs_path, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs_path, target_dir]) == working_dir_abs_path
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        string_output = []
        for i in os.listdir(target_dir):
            full_path = os.path.join(target_dir, i)
            is_directory = os.path.isdir(full_path)
            file_size = os.path.getsize(full_path)
            string_output.append(f"- {i}: file_size={file_size} bytes, is_dir={is_directory}")
        return "\n".join(string_output)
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