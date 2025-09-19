import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    file_path = os.path.abspath(os.path.join(working_directory, directory))

    if not file_path.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(file_path):
        return f'Error: "{directory}" is not a directory'

    try:
        output = []
        for item in os.listdir(file_path):
            item_path = os.path.join(file_path, item)
            size = os.path.getsize(item_path)
            is_dir_item = os.path.isdir(item_path)
            output.append(f"- {item}: file_size={size} byes, is_dir={is_dir_item}")

        return "\n".join(output)
    except Exception as e:
        return f"Error listing files: {e}"
