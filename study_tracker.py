
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "study_log.csv"

DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


# Class to represent one study session
class StudySession:

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def to_dict(self):
        return {
            "day": self.day,
            "subject": self.subject,
            "minutes": self.minutes
        }


# Load saved sessions from CSV
def load_sessions():

    try:
        df = pd.read_csv(CSV_FILE)

        required = ["day", "subject", "minutes"]

        if not all(column in df.columns for column in required):
            raise ValueError("CSV columns are incorrect.")

        if not df.empty:
            df["day"] = pd.to_numeric(df["day"], errors="raise")
            df["minutes"] = pd.to_numeric(
                df["minutes"], errors="raise"
            )

            if not df["day"].between(1, 7).all():
                raise ValueError("CSV contains an invalid day.")

            if (df["minutes"] <= 0).any():
                raise ValueError("CSV contains invalid minutes.")

            if df["subject"].isna().any():
                raise ValueError("CSV contains an empty subject.")

        return df

    except FileNotFoundError:
        print("Error: study_log.csv was not found.")
        print("Please create the CSV file first.")
        return pd.DataFrame(
            columns=["day", "subject", "minutes"]
        )

    except (ValueError, pd.errors.ParserError) as error:
        print("Error reading CSV:", error)
        return pd.DataFrame(
            columns=["day", "subject", "minutes"]
        )


# Add a new study session
def add_session():

    try:
        day = int(input("Enter day (1-7): "))

        if day < 1 or day > 7:
            print("Invalid day! Enter a number from 1 to 7.")
            return

        subject = input("Enter subject: ").strip()

        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))

        if minutes <= 0:
            print("Minutes must be a positive whole number.")
            return

        session = StudySession(day, subject, minutes)

        new_record = pd.DataFrame([session.to_dict()])

        file_exists = os.path.exists(CSV_FILE)

        new_record.to_csv(
            CSV_FILE,
            mode="a",
            header=not file_exists,
            index=False
        )

        print("Study session added successfully!")

    except ValueError:
        print("Invalid input! Please enter whole numbers.")

    except OSError as error:
        print("File error:", error)


# View all saved sessions
def view_sessions():

    df = load_sessions()

    if df.empty:
        print("No study sessions found.")
        return

    df["day_name"] = df["day"].astype(int).map(DAYS)

    print("\n========== SAVED STUDY SESSIONS ==========")
    print(df.to_string(index=False))


# Analyze study time using NumPy and Pandas
def show_summary():

    df = load_sessions()

    if df.empty:
        print("No data available for summary.")
        return

    try:
        minutes_array = np.array(df["minutes"], dtype=int)

        total = np.sum(minutes_array)
        average = np.mean(minutes_array)
        longest = np.max(minutes_array)

        print("\n========== STUDY SUMMARY ==========")

        print("Total study time:", total, "minutes")
        print("Average per session:", round(average, 2), "minutes")
        print("Longest session:", longest, "minutes")

        print("\nTotal minutes by subject:")

        subject_summary = df.groupby("subject")["minutes"].sum()
        print(subject_summary)

        print("\nTotal minutes by day:")

        day_summary = df.groupby("day")["minutes"].sum().sort_index()
        day_summary.index = [
            DAYS[int(day)] for day in day_summary.index
        ]

        print(day_summary)

    except (ValueError, TypeError) as error:
        print("Analysis error:", error)


# Generate bar and line charts
def display_charts():

    df = load_sessions()

    if df.empty:
        print("No data available to generate charts.")
        return

    try:
        # Bar chart: Subject-wise study time
        subject_data = df.groupby("subject")["minutes"].sum()

        plt.figure(figsize=(8, 5))
        subject_data.plot(kind="bar")

        plt.title("Total Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=0)
        plt.tight_layout()

        plt.savefig("study_by_subject.png")
        plt.show()
        plt.close()

        # Line chart: Day-wise study time
        day_data = df.groupby("day")["minutes"].sum().sort_index()

        day_names = [
            DAYS[int(day)] for day in day_data.index
        ]

        plt.figure(figsize=(8, 5))
        plt.plot(
            day_names,
            day_data.values,
            marker="o"
        )

        plt.title("Total Study Time by Day")
        plt.xlabel("Day")
        plt.ylabel("Total Minutes")
        plt.grid(True)
        plt.tight_layout()

        plt.savefig("study_by_day.png")
        plt.show()
        plt.close()

        print("Both charts saved successfully!")

    except (ValueError, OSError) as error:
        print("Chart generation error:", error)


# Main menu
def main():

    while True:

        print("\n================================")
        print("       STUDY TIME TRACKER")
        print("================================")
        print("1. Add Study Session")
        print("2. View All Sessions")
        print("3. Show Study Summary")
        print("4. Display Charts")
        print("5. Exit")

        try:
            choice = int(input("\nEnter your choice (1-5): "))

            if choice == 1:
                add_session()

            elif choice == 2:
                view_sessions()

            elif choice == 3:
                show_summary()

            elif choice == 4:
                display_charts()

            elif choice == 5:
                print("Thank you for using Study Time Tracker!")
                break

            else:
                print("Invalid choice! Select between 1 and 5.")

        except ValueError:
            print("Please enter a valid menu number.")


# Start the application
if __name__ == "__main__":
    main()
