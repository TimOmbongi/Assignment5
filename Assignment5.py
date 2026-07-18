# Program Name: Assignment5.py
# Course: IT3883/Section 52337
# Student Name: Tim Ombongi
# Assignment Number: Assignment 5
# Due Date: 07/17/2026
# Purpose: This program creates a SQLite database, reads temperature data from a file and calculate the average temperatures
# Resources: Course notes, Textbook, Pycharm.

import sqlite3

connection = sqlite3.connect("temperature.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Temperatures (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Day_Of_Week TEXT,
    Temperature_Value REAL
)
""")

cursor.execute("DELETE FROM Temperatures")

file = open("Assignment5input.txt", "r")

for line in file:
    data = line.split()

    day = data[0]
    temperature = float(data[1])

    cursor.execute(
        "INSERT INTO Temperatures (Day_Of_Week, Temperature_Value) VALUES (?, ?)",
        (day, temperature)
    )

file.close()

connection.commit()

days = ["Sunday", "Thursday"]

for i in range(2):
    cursor.execute(
        "SELECT AVG(Temperature_Value) FROM Temperatures WHERE Day_Of_Week = ?",
        (days[i],)
    )

    average = cursor.fetchone()[0]
    print("Average", days[i], "Temperature:", round(average, 2))

connection.close()