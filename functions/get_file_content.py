import os
from config import MAX_CHARS
from google.genai import types
def get_file_content(working_directory, file_path):
    try:
        abs_working_dir_path = os.path.abspath(working_directory)
        
        target_path = os.path.normpath(os.path.join(abs_working_dir_path, file_path))
        
        valid_target_path = os.path.commonpath([abs_working_dir_path, target_path]) == abs_working_dir_path
        
        if not valid_target_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_path, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"
    
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specific file. Returns the text content or an error if the file is not found or is outside the permitted directory. Large files will be truncated.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory (default is the working directory itself).",
            ),
        },
        required=["file_path"],
    ),
)