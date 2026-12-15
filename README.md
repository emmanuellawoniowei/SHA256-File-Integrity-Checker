# SHA-256 File Integrity Checker

## Project Overview

The SHA-256 File Integrity Checker is a Python-based cybersecurity project that uses cryptographic hashing to calculate file fingerprints and monitor file integrity.

It uses the SHA-256 hashing algorithm to generate unique hash values for files in a test folder. When a file is modified, its hash value changes, helping identify unexpected file modifications.

This project demonstrates the importance of cryptographic hashing in file integrity verification.

## Project Objectives

- Understand the concept of cryptographic hashing.
- Use Python's `hashlib` library to generate SHA-256 hashes.
- Read files in binary mode.
- Process files in 4096-byte chunks.
- Detect file modifications by comparing hash values.
- Handle missing or unreadable files without crashing.

## Technologies Used

- **Programming Language:** Python 3
- **Hashing Algorithm:** SHA-256
- **Python Libraries:** `hashlib`, `os`
- **Code Editor:** Visual Studio Code
- **Version Control:** Git and GitHub

## Project Structure

```text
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
```

## How to Run the Project

1. Clone this repository.
2. Open the project folder in Visual Studio Code.
3. Make sure Python 3 is installed.
4. Open the terminal in the project folder.
5. Run the following command:

```bash
python hash_checker.py
```

The program will calculate and display the SHA-256 hashes of files inside `test_folder`.

## Project Demonstration

### Initial Hash Results

The following screenshot shows the SHA-256 hashes generated for the original test files.

![Initial Hash Results](screenshots/initial%20hashes.png)

### File Modification Test

One character was added to `file1.txt`. The script was executed again to calculate the updated hashes.

The hash of `file1.txt` changed, while the hashes of the other unchanged files remained the same.

![Modified Hash Results](screenshots/modified%20hashes.png)

## Key Learning Outcomes

- Understanding SHA-256 cryptographic hashing.
- Using Python's `hashlib` library.
- Reading files in binary mode.
- Processing files in chunks.
- Understanding file integrity verification.
- Handling file-related exceptions.
- Using Git and GitHub for version control.

## Ethical and Legal Disclaimer

This tool is designed for educational purposes and is intended to monitor files within your own test folder.

Scanning, accessing, or attacking computer systems, networks, or files that you do not own or do not have explicit written permission to test may be illegal.

Always obtain proper authorization before performing cybersecurity testing.

## Project Status

Completed as a beginner cybersecurity internship project.