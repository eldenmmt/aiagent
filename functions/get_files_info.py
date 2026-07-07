import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Use this function to list files and directories inside a specific folder.",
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

        working_dir_abs = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        directory_items = os.listdir(target_dir)

        lines = []  
        for item in directory_items:
            full_item_path = os.path.join(target_dir, item)
            
            size = os.path.getsize(full_item_path)
            is_directory = os.path.isdir(full_item_path)
            
            lines.append(f"- {item}: file_size={size}, is_dir={is_directory}")
            
        
        return "\n".join(lines)
    except Exception as e:
        return f"Error {str(e)}"