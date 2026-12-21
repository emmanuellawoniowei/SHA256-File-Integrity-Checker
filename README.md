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
- Save a baseline of file hashes.
- Detect added, modified, and deleted files.
- Test the program using pytest.

## Technologies Used

- **Programming Language:** Python 3
- **Hashing Algorithm:** SHA-256
- **Python Libraries:** `hashlib`, `os`, `json`, `sys`
- **Testing Framework:** pytest
- **Code Editor:** Visual Studio Code
- **Version Control:** Git and GitHub

## Project Structure

```text
SHA256-File-Integrity-Checker/
│
├── screenshots/
│   ├── baseline command.png
│   ├── check command.png
│   ├── initial hashes.png
│   ├── modified hashes.png
│   └── pytest results.png
│
├── test_folder/
│   ├── file1.txt
│   ├── file2.txt
│   ├── file3.txt
│   ├── file4.txt
│   └── file6.txt
│
├── tests/
│   └── test_integrity.py
│
├── .gitignore
├── baseline.json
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

## Week 2: File Integrity Monitoring

In Week 2, the project was improved to save a baseline of file hashes and compare it with the current state of the test folder.

The program now uses `os.walk()` to scan files in the test folder and its subfolders.

### New Features

- Build a dictionary containing file paths and their SHA-256 hashes.
- Save file hashes in a `baseline.json` file.
- Compare current file hashes with the saved baseline.
- Detect added files.
- Detect modified files.
- Detect deleted files.
- Display a message when no changes are detected.

### How to Use the Week 2 Features

**1. Create a baseline**

Run the following command to calculate and save the current file hashes:

```bash
python hash_checker.py baseline
```

**2. Check file integrity**

Run the following command to compare the current files against the saved baseline:

```bash
python hash_checker.py check
```

The program will report added, modified, and deleted files.

**3. Run automated tests**

Run the following command to execute the pytest test suite:

```bash
python -m pytest -v
```

## Automated Testing

Six automated tests were created using pytest and temporary folders.

The tests cover:

- SHA-256 hash calculation.
- Building a folder snapshot.
- Including files inside subfolders.
- Detecting added files.
- Detecting modified files.
- Detecting deleted files.

All six automated tests passed successfully.

## Command Execution Screenshots

### 1. Creating the File Hash Baseline

The following screenshot shows the successful execution of the baseline command. The program calculates the SHA-256 hashes of files in the test folder and saves them in `baseline.json`.

![Baseline Command](screenshots/baseline%20command.png)

### 2. Checking File Integrity

The following screenshot demonstrates the file integrity check. The program compares the current file hashes with the saved baseline and reports added, modified, and deleted files.

![Check Command](screenshots/check%20command.png)

### 3. Running Automated Tests

The following screenshot shows the pytest results. All six automated tests passed successfully.

![Pytest Results](screenshots/pytest%20results.png)

## Key Learning Outcomes

- Understanding SHA-256 cryptographic hashing.
- Using Python's `hashlib` library.
- Reading files in binary mode.
- Processing files in chunks.
- Understanding file integrity verification.
- Handling file-related exceptions.
- Scanning directories recursively using `os.walk()`.
- Working with Python dictionaries and sets.
- Saving and loading data using JSON.
- Writing automated tests using pytest.
- Using Git and GitHub for version control.

## Ethical and Legal Disclaimer

This tool is designed for educational purposes and is intended to monitor files within your own test folder.

Scanning, accessing, or attacking computer systems, networks, or files that you do not own or do not have explicit written permission to test may be illegal.

Always obtain proper authorization before performing cybersecurity testing.

## Project Status

Completed as a beginner cybersecurity internship project.