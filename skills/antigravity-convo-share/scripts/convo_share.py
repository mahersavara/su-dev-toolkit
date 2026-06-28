import os
import sys
import shutil
import zipfile
import argparse

def get_antigravity_base():
    # Returns the user's home directory combined with .gemini/antigravity
    # os.path.expanduser('~') is fully cross-platform (Windows, macOS, Linux)
    return os.path.join(os.path.expanduser('~'), '.gemini', 'antigravity')

def export_convo(convo_id, output_path=None):
    base_dir = get_antigravity_base()
    convos_dir = os.path.join(base_dir, 'conversations')
    brain_dir = os.path.join(base_dir, 'brain')

    # Find conversation files in conversations directory
    convo_files = []
    if os.path.exists(convos_dir):
        for f in os.listdir(convos_dir):
            if f.startswith(convo_id):
                convo_files.append(os.path.join(convos_dir, f))

    # Find brain directory
    target_brain_dir = os.path.join(brain_dir, convo_id)
    has_brain = os.path.exists(target_brain_dir) and os.path.isdir(target_brain_dir)

    if not convo_files and not has_brain:
        print(f"Error: Could not find any files or brain directory for conversation ID '{convo_id}'")
        sys.exit(1)

    if not output_path:
        output_path = f"antigravity_convo_{convo_id}.zip"

    # Ensure parent directory for output zip exists
    out_dir = os.path.dirname(os.path.abspath(output_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    print(f"Exporting conversation '{convo_id}'...")
    print(f"Creating zip archive at: {output_path}")

    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # Add conversation files
        for fpath in convo_files:
            arcname = f"conversations/{os.path.basename(fpath)}"
            zipf.write(fpath, arcname)
            print(f"  + Added: {arcname}")

        # Add brain directory recursively
        if has_brain:
            for root, dirs, files in os.walk(target_brain_dir):
                for file in files:
                    fpath = os.path.join(root, file)
                    if os.path.abspath(fpath) == os.path.abspath(output_path):
                        continue
                    rel_path = os.path.relpath(fpath, target_brain_dir).replace('\\', '/')
                    arcname = f"brain/{convo_id}/{rel_path}"
                    zipf.write(fpath, arcname)
                    print(f"  + Added: {arcname}")

    print("\nExport completed successfully!")

def import_convo(zip_path):
    base_dir = get_antigravity_base()
    print(f"Importing conversation from archive: {zip_path}")
    print(f"Target Antigravity directory: {base_dir}")

    if not os.path.exists(zip_path):
        print(f"Error: Archive file not found at: {zip_path}")
        sys.exit(1)

    os.makedirs(os.path.join(base_dir, 'conversations'), exist_ok=True)
    os.makedirs(os.path.join(base_dir, 'brain'), exist_ok=True)

    convo_ids_imported = set()

    with zipfile.ZipFile(zip_path, 'r') as zipf:
        for member in zipf.infolist():
            parts = member.filename.split('/')
            if not parts or not parts[0]:
                continue

            if parts[0] == 'conversations' and len(parts) > 1:
                dest_file = os.path.join(base_dir, 'conversations', parts[1])
                os.makedirs(os.path.dirname(dest_file), exist_ok=True)

                if member.is_dir():
                    continue

                with zipf.open(member) as source, open(dest_file, 'wb') as target:
                    shutil.copyfileobj(source, target)
                print(f"  extracted: {dest_file}")

                convo_id = parts[1].split('.')[0]
                convo_ids_imported.add(convo_id)

            elif parts[0] == 'brain' and len(parts) > 2:
                convo_id = parts[1]
                convo_ids_imported.add(convo_id)

                rel_path = os.path.join(*parts[2:])
                dest_file = os.path.join(base_dir, 'brain', convo_id, rel_path)
                os.makedirs(os.path.dirname(dest_file), exist_ok=True)

                if member.is_dir():
                    continue

                with zipf.open(member) as source, open(dest_file, 'wb') as target:
                    shutil.copyfileobj(source, target)
                print(f"  extracted: {dest_file}")

    print("\nImport completed successfully!")
    if convo_ids_imported:
        print("Imported Conversation IDs:")
        for cid in convo_ids_imported:
            print(f"  - {cid}")
            print(f"    To resume, run:")
            print(f"      agy --conversation {cid}")
            print(f"    Or use `/resume` in the interactive console.")
    else:
        print("No conversation files were found in the archive.")

def main():
    parser = argparse.ArgumentParser(description="Antigravity Conversation Share Utility")
    subparsers = parser.add_subparsers(dest="action", required=True, help="Action to perform")

    # Export parser
    export_parser = subparsers.add_parser("export", help="Export a conversation state to a zip archive")
    export_parser.add_argument("convo_id", type=str, help="The UUID of the conversation to export")
    export_parser.add_argument("-o", "--output", type=str, default=None, help="Output path for the zip file (default: ./antigravity_convo_<id>.zip)")

    # Import parser
    import_parser = subparsers.add_parser("import", help="Import a conversation state from a zip archive")
    import_parser.add_argument("zip_path", type=str, help="The path to the exported zip file")

    args = parser.parse_args()

    if args.action == "export":
        export_convo(args.convo_id, args.output)
    elif args.action == "import":
        import_convo(args.zip_path)

if __name__ == "__main__":
    main()
