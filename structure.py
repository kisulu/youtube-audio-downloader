import os

structure = {
    "youtube-audio-downloader": {
        "app": [
            "__init__.py",
            "downloader.py",
            "file_reader.py",
            "utils.py"
        ],
        "data": ["links.txt"],
        "downloads": [],
        "": ["main.py", "requirements.txt", "README.md", ".env"]
    }
}

def create_structure(base_path, tree):
    for folder, contents in tree.items():
        folder_path = os.path.join(base_path, folder)
        os.makedirs(folder_path, exist_ok=True)

        if isinstance(contents, list):
            for file in contents:
                open(os.path.join(folder_path, file), 'a').close()
        elif isinstance(contents, dict):
            create_structure(folder_path, contents)

create_structure(".", structure)

print("Project structure created!")