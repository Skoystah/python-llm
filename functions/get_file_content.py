import os
from config import MAX_FILE_CHAR_LENGTH


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    full_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not full_file_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(full_file_path) as f:
            contents = "\n".join(f.readlines())

        if len(contents) > MAX_FILE_CHAR_LENGTH:
            return (
                contents[:MAX_FILE_CHAR_LENGTH]
                + f'[...File "{file_path}" truncated at {MAX_FILE_CHAR_LENGTH} characters]'
            )
        else:
            return contents
    except Exception as e:
        return f"Error processing output: {e}"
