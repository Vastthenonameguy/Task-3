# 📂 Basic File Handling in Python

A simple Python project that demonstrates file handling operations such as reading data from a text file, finding and replacing specific words, and saving the updated content back to the same file. The project also includes error handling to manage common file-related issues gracefully.

This project was developed as part of my Python Development Internship at SaiKet Systems to strengthen my understanding of file input/output, string manipulation, and exception handling in Python.

---

## 📖 Project Overview

This program reads text from a file, searches for a user-specified word, replaces it with a new word, and writes the updated content back to the file. It also handles common file-related exceptions such as missing files or permission issues to ensure smooth execution.

---

## ✨ Features

- Reads content from a text file
- Finds and replaces a specific word in the file
- Saves the modified content back to the same file
- Handles errors like:
  - File not found
  - Permission denied
  - Unexpected exceptions
- Simple and beginner-friendly Python code

---

## 🛠 Technologies Used

- Python 3
- File Handling (`open`, `read`, `write`)
- String Manipulation
- Exception Handling

---

## 📂 Project Structure

```text
basic-file-handling/
│
├── file_handling.py
├── data.txt
├── README.md
└── .gitignore
```

---

## 🚀 Getting Started

### Prerequisites

Make sure Python 3 is installed on your system.

```bash
python --version
```

### Run the Program

```bash
python file_handling.py
```

---

## 📄 Example Input / Output

**Original `data.txt` content:**

```text
Python is a powerful programming language.
Python is widely used in data science, web development, and automation.
Learning Python helps build strong problem-solving skills.
```

**User input:**

```text
Enter the word you want to replace: Python
Enter the new word: Java
```

**Updated `data.txt` content:**

```text
Java is a powerful programming language.
Java is widely used in data science, web development, and automation.
Learning Java helps build strong problem-solving skills.
```

---

## 📚 Learning Outcomes

Through this project, I practiced:

- Reading and writing files in Python
- Performing word replacement in file content
- Handling exceptions in file operations
- Building a simple real-world console application

---

## 🔮 Future Enhancements

Potential improvements for future versions:

- Allow the user to choose a custom file name
- Add support for replacing multiple words at once
- Create a backup file before modifying the original
- Add a menu-driven interface for multiple file operations

---

## 👨‍💻 Author

**Siddharth Sudhir**  
B.Tech CSE (AI) Student at Shoolini University  
Python Development Intern at SaiKet Systems
