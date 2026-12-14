<div align="center">

# 🎓 Student Grade Management System

**A procedural Python CLI program for recording student marks across five subjects, computing grades and pass/fail status, and generating class statistics.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Paradigm](https://img.shields.io/badge/Style-Procedural%20CLI-0284C7?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero-10B981?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)

</div>

---

## 📌 Overview

**Student Grade Management System** collects five subject marks (out of 100 each, 500 total) for each student, calculates totals and percentages, assigns letter grades and pass/fail status, and prints an individual **Grade Report** followed by **Class Statistics** (total students, pass/fail counts, class average, highest percentage, and lowest percentage).

### ✨ Features
* **Student Record Collection:** Captures student name (formatted with `.strip().title()`), roll number, and 5 subject marks.
* **Automatic Grading & Pass/Fail Status:** Computes `total` and `percentage` (`(total / 500) * 100`) and maps percentages to grades `A+` through `F`.
* **Formatted Grade Report:** Prints each student's name, roll number, marks list, total, percentage, grade, and status.
* **Class Statistics:** Computes total student count, passed/failed counts, class average percentage, highest percentage, and lowest percentage.

---

## 📊 Grading Scale

| Percentage | Grade | Status |
| :--- | :--- | :--- |
| **90% and above** | `A+` | Pass |
| **80% – 89.99%** | `A` | Pass |
| **70% – 79.99%** | `B` | Pass |
| **60% – 69.99%** | `C` | Pass |
| **50% – 59.99%** | `D` | Pass |
| **40% – 49.99%** | `E` | Pass |
| **Below 40%** | `F` | Fail |

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.8 or higher** installed on your system.
* Verify your installation:
  ```bash
  python --version
  ```

### 📥 Download & Run

#### Option 1: Clone via Git
```bash
git clone [https://github.com/MadhsuudhanBiradar/student-grade-management.git](https://github.com/MadhsuudhanBiradar/student-grade-management.git)
cd student-grade-management
python grade_management.py
```

#### Option 2: Download ZIP
1. Click the green **`<> Code`** button on the repository page and choose **`Download ZIP`**.
2. Extract the folder and open a terminal inside it.
3. Run the script:
   ```bash
   python grade_management.py
   ```

---

## 💻 Example Output

```text
==================================================
          Student grade Management System         
==================================================
Enter the number of students: 2

--- Student 1 ---
Enter the name of the Student: sri
Enter the roll number: 1
Enter the marks of subject 1 : 45
Enter the marks of subject 2 : 56
Enter the marks of subject 3 : 47
Enter the marks of subject 4 : 87
Enter the marks of subject 5 : 65

--- Student 2 ---
Enter the name of the Student: sam
Enter the roll number: 2
Enter the marks of subject 1 : 56
Enter the marks of subject 2 : 47
Enter the marks of subject 3 : 86
Enter the marks of subject 4 : 87
Enter the marks of subject 5 : 47

==================================================
                   Grade report                   
==================================================
Name : Sri
Roll No : 1
Marks : [45.0, 56.0, 47.0, 87.0, 65.0]
Total : 300.00 | Percentage : 60.00%
Grade : C | Status : Pass
--------------------------------------------------
Name : Sam
Roll No : 2
Marks : [56.0, 47.0, 86.0, 87.0, 47.0]
Total : 323.00 | Percentage : 64.60%
Grade : C | Status : Pass
--------------------------------------------------

==================================================
                 Class Statistics                 
==================================================
Total Students: 2
Passed: 2
Failed: 0

Class Average: 62.30%
Highest Percentage: 64.60%
Lowest Percentage: 60.00%
```

---

## 📂 Project Structure

```text
student-grade-management/
├── grade_management.py   # Main script for entry, grade report, and class stats
└── README.md             # Project documentation and setup guide
```

---

## 🔮 Future Improvements
* [ ] Add input validation (`try/except` and `0–100` mark bounds) to handle invalid entries cleanly.
* [ ] Add search by student name or roll number and subject-wise average breakdowns.
* [ ] Support exporting reports to `.txt` or `.csv` files.

---

## 👤 Author

**Madhusudhan Biradar**
* GitHub: [@MadhsuudhanBiradar](https://github.com/MadhsuudhanBiradar)
* LinkedIn: [Madhusudhan Biradar](https://www.linkedin.com/in/madhusudhan-biradar-35b9292a6)
* Email: [madhusudhanbiradar662@gmail.com](mailto:madhusudhanbiradar662@gmail.com)
