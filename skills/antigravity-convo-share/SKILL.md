---
name: antigravity-convo-share
description: Backs up, transfers, exports, or imports Antigravity conversation and brain states using a cross-platform zip archive. Use when the user asks to transfer, sync, share, back up, or import/export a conversation.
---

# Antigravity Conversation Sharing Skill

This skill allows the agent to backup/export a conversation session or import one from another computer. 

The underlying implementation uses a standard Python script located at `scripts/convo_share.py`.

## Exporting a Conversation
To export a conversation to a zip archive:
1. Run the Python script with the `export` action:
   ```bash
   python scripts/convo_share.py export <conversation_id> --output <path_to_output_zip>
   ```
2. If `--output` is omitted, it will default to saving as `antigravity_convo_<conversation_id>.zip` in the current working directory.

## Importing a Conversation
To import a conversation from a zip archive:
1. Run the Python script with the `import` action:
   ```bash
   python scripts/convo_share.py import <path_to_zip_file>
   ```
2. The script extracts the files to the correct target folders on the host operating system.
3. Open the corresponding workspace/repository and resume the conversation using:
   ```bash
   agy --conversation <conversation_id>
   ```
   or typing `/resume` in the prompt.
