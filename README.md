
# Study Time Tracker

## 1. Project Overview

Study Time Tracker is a menu-driven Python application
that helps students record and analyze their study time
over a period of one week.

## 2. Program Design

Each study session contains three fields:

- Day: Integer from 1 to 7.
- Subject: Name of the subject.
- Minutes: Positive whole number.

A StudySession class is used to represent each session.

## 3. Features

1. Add a study session.
2. View saved sessions.
3. Calculate total study time.
4. Calculate average minutes per session.
5. Find the longest session.
6. Group study time by subject and day.
7. Generate a subject-wise bar chart.
8. Generate a day-wise line chart.
9. Save records in a CSV file.

## 4. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- CSV file handling
- Object-Oriented Programming

## 5. Files Included

- study_tracker.py: Main application.
- study_log.csv: Sample study records.
- study_by_subject.png: Subject-wise bar chart.
- study_by_day.png: Day-wise line chart.
- README.md: Project documentation.

## 6. Installation

Install the required libraries:

```bash
python -m pip install numpy pandas matplotlib
```

## 7. How to Run

Open the project folder in VS Code.

Run:

```bash
python study_tracker.py
```

## 8. Sample Data

The sample CSV contains 10 sessions across
three subjects and five different days.

## 9. Expected Results

- Total study time: 415 minutes.
- Average study time: 41.5 minutes.
- Longest session: 60 minutes.

Subject-wise totals:

- Python: 190 minutes.
- Math: 115 minutes.
- English: 110 minutes.

Day-wise totals:

- Monday: 75 minutes.
- Tuesday: 100 minutes.
- Wednesday: 80 minutes.
- Thursday: 80 minutes.
- Friday: 80 minutes.

## 10. Testing

### Test 1: Valid entry

Input: Day 6, Computer, 40 minutes.

Expected: Study session added successfully.

### Test 2: Invalid minutes

Input: -20 minutes.

Expected: Error message displayed.
Invalid record is not saved.

### Test 3: Missing CSV

Temporarily rename study_log.csv and select
View All Sessions.

Expected: Clear file-not-found message.
The program should not crash.

## 11. Observations

1. Python has the highest study time with 190 minutes,
followed by Math with 115 minutes and English with 110 minutes.

2. Tuesday has the highest recorded study time with
100 minutes, while Monday has 75 minutes.

## 12. Conclusion

The application successfully records, stores,
analyzes and visualizes weekly study time using Python.
