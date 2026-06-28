# su-dev-toolkit

Welcome to **su-dev-toolkit**! This repository houses developer utilities and custom skills designed to supercharge your Google Antigravity developer workflow.

## Repository Structure

*   `README.md` (This file)
*   `skills/`
    *   `antigravity-convo-share/` - A custom skill to export, import, and share Antigravity conversations and brain states across different machines.

---

## Google Antigravity Conversation Share Skill (`antigravity-convo-share`)

This custom skill allows Google Antigravity agents to package conversation databases, transcripts, and artifacts into portable ZIP archives, and extract them on target computers.

### Features
* **Full Context Portability**: Packages SQLite databases (`.db`), WAL log files (`.db-shm`, `.db-wal`), legacy protocol buffers (`.pb`), and all brain artifacts (`walkthrough.md`, `task.md`, `implementation_plan.md`, and execution transcripts).
* **Cross-Platform Compatibility**: Written in pure Python 3 using standard built-in libraries. Works on Windows, macOS, and Linux out-of-the-box.
* **Zip-Bomb Self-Exclusion**: Intelligent recursive checking prevents packaging the output archive itself.

### Installation / Integration

To integrate this skill:
1. Clone this repository.
2. Copy the `skills/antigravity-convo-share` directory into your global Antigravity custom skills folder:
   * **Windows**: `%USERPROFILE%\.gemini\config\skills\antigravity-convo-share`
   * **macOS / Linux**: `~/.gemini/config/skills/antigravity-convo-share`
3. Google Antigravity will automatically discover the skill on the next execution.

### Usage Instructions

#### 1. Exporting a Conversation
Locate your conversation UUID and run:
```bash
python skills/antigravity-convo-share/scripts/convo_share.py export <conversation_uuid> [-o <output_zip_path>]
```
*(If `-o` is omitted, the zip file defaults to `antigravity_convo_<conversation_uuid>.zip` in the current working directory.)*

#### 2. Importing a Conversation
On the destination computer, restore the archive using:
```bash
python skills/antigravity-convo-share/scripts/convo_share.py import <path_to_zip>
```

#### 3. Resuming the Imported Session
To resume the imported conversation, open the corresponding workspace/repository and run:
```bash
agy --conversation <conversation_uuid>
```
Or type `/resume` (or `/switch`) in the interactive console.
