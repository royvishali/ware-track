mimport os

def replace_in_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        new_content = content.replace("title: 'GreaterWMS'", "title: 'SmartWMS'")
        
        if content != new_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated: {filepath}")
        else:
            print(f"No change: {filepath}")
            
    except Exception as e:
        print(f"Error processing {filepath}: {e}")

def process_directory(root_dir):
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file == 'index.js':
                replace_in_file(os.path.join(root, file))

dirs_to_process = [
    r'c:\Users\royvi\GreaterWMS-amk\app\src\i18n',
    r'c:\Users\royvi\GreaterWMS-amk\templates\src\i18n'
]

for d in dirs_to_process:
    if os.path.exists(d):
        process_directory(d)
    else:
        print(f"Directory not found: {d}")
