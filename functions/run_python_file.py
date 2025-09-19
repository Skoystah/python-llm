import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    full_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not full_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(full_file_path):
        return f'Error: File "{file_path}" not found'

    if not full_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    try:
        completed_process = subprocess.run(
            ["python", full_file_path, *args],
            timeout=30,
            cwd=abs_working_dir,
            stderr=subprocess.STDOUT,
            stdout=subprocess.PIPE,
        )

        if completed_process.stdout is None:
            return "No output captured from the process."

        return_string = f"STDOUT: {completed_process.stdout.decode('utf-8')} | STDERR: {completed_process.stderr}"
        if completed_process.returncode != 0:
            return_string += (
                f" | Process exited with code {completed_process.returncode}"
            )

        return return_string
    except Exception as e:
        return f"Error executing Python file: {e}"
