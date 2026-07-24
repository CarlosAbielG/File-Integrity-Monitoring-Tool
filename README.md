# File-Integrity-Monitoring-Tool

Build a python based file monitoring tool that obtains files and converts them into SHA-256 baselines and detects any sort of modification such as creation, edition and deletion.

Recursion was implementing into the scanning and used JSON baseline as storage with terminal baser control to simluate basic security file monitoring.

Structure will be changed and different features will be added to impove the efficiency and user control.

## Requirements

* Python3 (No expternal packages required)
* Standard python libraries: hashlib, json, pathlib 

## Instructions 

1. Create a folder to monitor "Test_Folder", if you already have a folder you want to monitor, skip to step 3.
2. Add a few test files to the folder, for example: file1.txt, file2.py, file3.docx.
3. Open terminal in the File Integrity Monitoring Tool project folder, where fim.py is located.
4. Start the program: python fim.py
5. Select option 1 to save the folders current state as the verified trusted baseline
6. Select option 2 to scan the folder for changes. If not changes have been made a message should be displayed "No changes detected".
7. Modify, delete or add a file in the monitored folder. Then select option 2 again to view the detected changes.
8. Review results: 
    * If the changes are authorized, select option 1 to save the current state as the new verified and trusted baseline.
    * If the changes are unauthorized, restore the original files and select option 2 again to confirm the folder is unchanged. 
9. Select option 3 when you are done to exit the program. 

## Module layout

- 'fim.py' runs the program and siplays the menu in the terminal.
- 'hasher.py' creates the SHA-256 hashes for files.
- 'scanner.py' scans the selected folder and records each files hash.
- 'baseline.py' saves and loads the trusted baseline in a 'baseline.json'.
- 'compare.py' compares the current scan with the previous saved baseline. 

## Testing

Tool was tested using different sample folders containig a variety of file types such as docx, ppt, .py, .txt.

1. **Create baseline:** confirmed that the program saves the original file hashes in 'baseline.json'
2. **No changes:** confirmed that the tool reports no changes when the folder remains unchanged.
3. **Modified file:** confirmed that the editiing of any file displays a modified file alert.
4. **New file:** confirmed that creating a new file displays a new file alert.
5. **Delete file:** confirmed that removing a file will display a deleted file alert.
6. **Authorized change:** confirmed that creating a new baseline accepts approved changes as the new trusted folder status.

