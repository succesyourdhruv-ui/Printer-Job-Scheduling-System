# 🖨️ Printer Job Scheduling System

A menu-driven **Printer Job Scheduling System** developed using Python. This project demonstrates the implementation of **Linear Queue and Circular Queue** data structures to manage and process printer jobs efficiently.

## 📌 Project Overview

The Printer Job Scheduling System manages multiple print requests using queue operations. Each print job contains a unique Job ID and File Name.

The project implements two types of queues:

- **Linear Queue:** Follows the FIFO (First In, First Out) principle.
- **Circular Queue:** Uses a circular approach to manage print jobs and reuse available queue positions.

## ✨ Features

- Add print jobs to a Linear Queue.
- Process and remove print jobs from a Linear Queue.
- Display all pending linear print jobs.
- Add print jobs to a Circular Queue.
- Process and remove print jobs from a Circular Queue.
- Display all pending circular print jobs.
- Queue overflow and underflow handling.
- Interactive menu-driven interface.
- Maximum queue capacity of 5 jobs.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Concepts:** Data Structures and Algorithms
- **Data Structures:** Linear Queue and Circular Queue
- **Principle:** FIFO (First In, First Out)

## 📂 Project Structure

```text
Printer-Job-Scheduling-System/
│
├── dsa.py
└── README.md
```

## ⚙️ How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Printer-Job-Scheduling-System
```

### Step 3: Run the Python Program

```bash
python dsa.py
```

**Note:** Python 3.x must be installed on your system. No external libraries are required.

## 📋 Menu Options

| Choice | Operation |
|---|---|
| 1 | Add Print Job (Linear Queue) |
| 2 | Print Job (Linear Queue) |
| 3 | Display Linear Queue |
| 4 | Add Print Job (Circular Queue) |
| 5 | Print Job (Circular Queue) |
| 6 | Display Circular Queue |
| 7 | Exit |

## 🔄 Working Principle

### 1. Linear Queue

A Linear Queue follows the FIFO principle, where the first inserted job is processed first.

**Example:**

```text
Front → [Job 101] [Job 102] [Job 103] ← Rear
```

### 2. Circular Queue

A Circular Queue logically connects the last position to the first position, allowing efficient reuse of available positions.

**Example:**

```text
       [Job 101]
     /           \
[Job 104]       [Job 102]
     \           /
       [Job 103]
```

## 💡 Sample Output

```text
================================
 PRINTER JOB SCHEDULING SYSTEM
================================
1. Add Print Job (Linear Queue)
2. Print Job (Linear Queue)
3. Display Linear Queue
4. Add Print Job (Circular Queue)
5. Print Job (Circular Queue)
6. Display Circular Queue
7. Exit

Enter Your Choice: 1

Enter Job ID: 101
Enter File Name: Assignment.pdf

Print Job Added Successfully!
```

## 🎯 Learning Outcomes

- Understanding Linear Queue and Circular Queue.
- Implementing FIFO operations.
- Learning insertion and deletion operations.
- Understanding queue overflow and underflow.
- Applying data structures to a real-world printer scheduling problem.

## 🚀 Future Improvements

- Implement a graphical user interface (GUI).
- Add printer priority scheduling.
- Store print job history.
- Support multiple printers.
- Implement a real circular queue using a fixed-size array.

## 👨‍💻 Author

**Dhruv Jain**

B.Tech – Computer Science & Engineering (AI)

**Project:** Printer Job Scheduling System

---

⭐ If you find this project useful, consider giving the repository a star!

