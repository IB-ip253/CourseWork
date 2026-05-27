import os

def collect_code(start_dir, output_file):
    extensions = ('.py', '.json')
    with open(output_file, 'w', encoding='utf-8') as outfile:
        for root, dirs, files in os.walk(start_dir):
            if '__pycache__' in root or '.git' in root or '.venv' in root:
                continue
            
            for file in files:
                if file.endswith(extensions) and file != 'collector.py':
                    full_path = os.path.join(root, file)
                    rel_path = os.path.relpath(full_path, start_dir)
                    
                    outfile.write(f"\n{'='*50}\n")
                    outfile.write(f"ФАЙЛ: {rel_path}\n")
                    outfile.write(f"{'='*50}\n\n")
                    
                    with open(full_path, 'r', encoding='utf-8') as infile:
                        outfile.write(infile.read())
                        outfile.write("\n")

collect_code('.', 'all_code.txt')