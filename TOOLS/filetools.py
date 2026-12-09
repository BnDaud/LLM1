import os
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()

projectroot = os.getenv("PROJECTROOT")



def check_path(path):
    """
    Resolve a file or directory path relative to the project root.

    Use this function when another tool needs to resolve a path before
    reading, writing, listing, or creating files and directories.

    Args:
        path (str): An absolute path beginning with PROJECTROOT, or a
            path relative to PROJECTROOT.

    Returns:
        str: The resolved path.

    Note:
        Relative paths are joined to PROJECTROOT. Ensure PROJECTROOT
        is configured in the environment.
    """
    if path.startswith(projectroot):
        return path

    return os.path.join(projectroot, path)



@tool
def readFileContent(relative_path: str):
    """
    Read the entire contents of a file.

    The user may provide a filename with or without its extension.
    If the file has no extension in the supplied path, search for a
    matching filename under PROJECTROOT.

    Examples:
        'TOOLS/testing.txt' -> reads testing.txt
        'TOOLS/testing'     -> resolves testing.txt if it exists
        'testing'           -> searches the project for a matching file

    Args:
        relative_path: Relative file path or filename, with or without
            an extension.

    Returns:
        dict: File content and resolved path on success, or an error
        message if the file cannot be found or is ambiguous.
    """
    path = check_path(relative_path)

    # First, try the exact path.
    if os.path.isfile(path):
        matches = [path]

    else:
        # Search the project for a matching filename.
        filename = os.path.basename(relative_path)
        name, extension = os.path.splitext(filename)
        target_name = filename if extension else name

        matches = []

        for root, subdirs, files in os.walk(projectroot):
            subdirs[:] = [
                d for d in subdirs
                if not d.startswith(".") and
                os.path.join(root, d) != os.path.join(root, ".git")
            ]

            for file in files:
                candidate_name = os.path.splitext(file)[0]

                if candidate_name == target_name:
                    # If a directory was specified, restrict the search
                    # to that directory.
                    if os.path.dirname(relative_path):
                        expected_dir = os.path.dirname(path)

                        if os.path.abspath(root) != os.path.abspath(expected_dir):
                            continue

                    matches.append(os.path.join(root, file))

    if not matches:
        return {
            "status": "error",
            "message": f"No matching file found for '{relative_path}'."
        }

    if len(matches) > 1:
        return {
            "status": "error",
            "message": f"Multiple matching files found: {matches}. "
                       "Provide the directory or extension."
        }

    absolute_path = matches[0]

    try:
        with open(absolute_path, "r", encoding="utf-8") as f:
            return {
                "content": f.read(),
                "readFrom": absolute_path
            }

    except (OSError, UnicodeDecodeError) as e:
        return {
            "status": "error",
            "message": str(e),
            "readFrom": absolute_path
        }



@tool
def writeToFile(relative_path: str, content: str):
    """
    Write content to a file.

    If the user supplies a filename without an extension,
    search PROJECTROOT for a matching file.

    If exactly one file matches, overwrite its contents.
    If multiple files match, return an ambiguity error.
    If no file matches, return an error rather than creating
    a potentially unintended file.

    Args:
        relative_path: File path or filename, with or without extension.
        content: The complete content to write.

    Returns:
        A dictionary containing the operation status and resolved path.
    """
    # Reuse the filename-resolution logic from readFileContent.
    resolved = check_path(relative_path)

    if isinstance(resolved, dict):
        return resolved

    try:
        with open(resolved, "w", encoding="utf-8") as file:
            file.write(content)

        return {
            "status": "success",
            "message": "File content written successfully.",
            "savedpath": resolved
        }

    except OSError as e:
        return {
            "status": "error",
            "message": str(e),
            "path": resolved
        }




@tool
def getPathdir_and_listfiles(relative_path: str | None = None):
    """
    List files and subdirectories recursively within a directory.

    If no path is provided, the project root directory is used by default.

    Use this tool to explore the project structure, discover files,
    locate files before reading them, or inspect a specific directory.

    Args:
        relative_path (str | None): Directory path relative to PROJECTROOT,
            or an absolute path beginning with PROJECTROOT.
            Defaults to PROJECTROOT when omitted or None.

    Returns:
        dict: Maps directory paths to lists of filenames.
        str: An explanatory message if no directories are discovered.

    Important:
        This tool only lists files and directories. It does not read
        file contents or modify the filesystem.
    """
    path = check_path(relative_path or projectroot)

    dirs = {}

    for root, subdirs, files in os.walk(path):
        subdirs[:] = [d for d in subdirs if not d.startswith(".")]
        dirs[root] = files

    if not dirs:
        return (
            f"No directories found at '{path}'. "
            "Check whether the path exists and is accessible."
        )

    return dirs



@tool
def create_dirs(relative_path):
    """
    Create a directory and any missing parent directories.

    Use this tool when a directory is required but does not yet exist,
    for example, before creating a new file inside that directory.

    Args:
        relative_path (str): The directory path relative to PROJECTROOT,
            or an absolute path beginning with PROJECTROOT.

    Returns:
        dict: A status message and the resolved directory path.

    Important:
        Existing directories are left intact. This function does not
        delete or overwrite files inside an existing directory.
    """
    path = check_path(relative_path)

    mkdir = os.makedirs(path, exist_ok=True)

    if len(os.listdir(path)) > 0:
        return {"status": "The dir already exists", "path": path}

   

    return {"status": "successfully created", "path": path}


if __name__ == "__main__":
    relative_path = "home/bndaud/Desktop/Week3/TOOLS/testing.txt"

    # content = readFileContent(relative_path)
    # content = writeToFile(relative_path, content="sss")
    # content = getPathdir_and_listfiles(projectroot)
    content = create_dirs(projectroot + "/testing")

    print(content)