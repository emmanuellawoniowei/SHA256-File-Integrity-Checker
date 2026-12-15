# SHA-256 File Integrity Checker

## Project Overview

This project is a beginner-level cybersecurity tool developed using Python. It calculates SHA-256 cryptographic hashes for files inside a designated test folder. The project demonstrates how even a small modification to a file produces a different SHA-256 hash, making hashing useful for file integrity verification.

## Project Objectives

- Understand cryptographic hashing.
- Learn how SHA-256 works.
- Calculate file hashes using Python.
- Read files in binary mode.
- Process files in 4096-byte chunks.
- Demonstrate file integrity verification.
- Handle missing and unreadable files.

## Technologies Used

- Python 3
- hashlib
- os
- Git
- GitHub
- Visual Studio Code

## Project Structure

SHA256-File-Integrity-Checker/
│
├── screenshots/
│   ├── initial hashes.png
│   └── modified hashes.png
│
├── test_folder/
│   ├── file1.txt
│   ├── file2.txt
│   ├── file3.txt
│   ├── file4.txt
│   └── file5.txt
│
├── hash_checker.py
│
└── README.md

## How to Run the Project

1. Clone this repository.
2. Open the project folder in VS Code.
3. Make sure Python 3 is installed.
4. Open the terminal.
5. Run the following command:

   python hash_checker.py

The program will calculate and display the SHA-256 hashes of files in test_folder.

## Project Demonstration

### Initial Hash Results

The following screenshot shows the SHA-256 hashes generated for the original test files.

![Initial Hash Results](screenshots/initial hashes.png)

### File Modification Test

One character was added to file1.txt. The script was executed again to calculate the updated hashes.
The hash of file1.txt changed, while the hashes of the other unchanged files remained the same.

![Modified Hash Results](screenshots/modified hashes.png)

## Key Learning Outcomes

- Understanding SHA-256 cryptographic hashing.
- Using Python's hashlib library.
- Reading files in binary mode.
- Processing files in chunks.
- Understanding file integrity verification.
- Handling file-related exceptions.
- Using Git and GitHub for version control.

## Ethical and Legal Disclaimer

This project is designed exclusively to monitor files inside my own test folder.

Scanning or attacking systems you do not own or have explicit permission to test maybe illegal.

Always obtain proper authorization before conducting security testing.

## Project Status

Completed as a beginner cybersecurity internship exercise.
