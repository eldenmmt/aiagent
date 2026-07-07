import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
       "description": "Use this function to execute, run, or try a Python file (.py) and see its output/results.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The relative path to the Python file (.py) to execute.",
                },
                "args": {
                    "type": "array",
                    "description": "Optional command-line arguments to pass to the script.",
                    "items": {
                        "type": "string"
                    },
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
        try:
            working_dir_abs = os.path.abspath(working_directory)

            target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

            valid_target_file_path = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs

            if not valid_target_file_path:
                return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

            if not os.path.isfile(target_file_path):
                return f'Error: "{file_path}" does not exist or is not a regular file'
            
            if not target_file_path.endswith(".py"):
                return f'Error: "{file_path}" is not a Python file'

            command = ["python", target_file_path]

            if args:
                command.extend(args)

            result = subprocess.run(
                 command,
                 cwd=working_dir_abs,
                 capture_output=True,
                 text=True,
                 timeout=30
            )

            output_parts = []

            if result.returncode != 0:
                 output_parts.append(f"Process exited with code {result.returncode}")

            if not result.stdout.strip() and not result.stderr.strip():
                output_parts.append("No output produced")
            else:
                if result.stdout:
                    output_parts.append(f"STDOUT:\n{result.stdout}")
                if result.stderr:
                    output_parts.append(f"STDERR:\n{result.stderr}")

            return "\n".join(output_parts).strip()

        except Exception as e:
            return f"Error: executing Python file: {e}"