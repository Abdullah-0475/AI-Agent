import os
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_working_dir_path, file_path))
        
        if os.path.commonpath([abs_working_dir_path, target_path]) != abs_working_dir_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args:
            command.extend(args)
        process_output = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output = []
        
        if process_output.returncode != 0:
            output.append(f"Process exited with code {process_output.returncode}")
            
        has_stdout = bool(process_output.stdout and process_output.stdout.strip())
        has_stderr = bool(process_output.stderr and process_output.stderr.strip())
        if not has_stdout and not has_stderr:
            output.append("No output produced")
        else:
            if has_stdout:
                output.append(f"STDOUT:\n{process_output.stdout}")
            if has_stderr:
                output.append(f"STDERR:\n{process_output.stderr}")
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python script in a separate process and returns the output (STDOUT/STDERR). The execution time is limited to 30 seconds.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the .py file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list of command-line arguments to pass to the Python script.",
                items=types.Schema(
                    type=types.Type.STRING
                ),
            ),
        },
        required=["file_path"],
    ),
)