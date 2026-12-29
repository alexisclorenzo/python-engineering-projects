"""
Alexis Carvajal Lorenzo

GE 1501 - Python Files and Lists

Reads patient data and calculates average age and diabetes percentage.

References: Prof. Angelina Jay, Lecture 32: Python File In/Out,

slides 12-19; OpenAI ChatGPT (December 6, 2026), assisted with code."""e

 

# Calculate the average age of the patients.

def average_age(ages):

    total_age = 0

    for i in range(len(ages)):

        total_age = total_age + ages[i]

    return total_age / len(ages)

# Calculate the percentage of patients diagnosed with diabetes.

def diabetes_percentage(diagnoses):

    positive_count = 0

    for i in range(len(diagnoses)):

        if diagnoses[i] == "Y":

            positive_count = positive_count + 1

    return positive_count / len(diagnoses) * 100

# Ask the user for the file name and open the file.

filename = input("Enter the data file name: ")

my_file = open(filename, "r")

# Read each line and split it into a list.
names = my_file.readline().split()
ages = my_file.readline().split()
diagnoses = my_file.readline().split()
my_file.close()


# Convert the ages from strings to integers.

for i in range(len(ages)):

    ages[i] = int(ages[i])

# Call both functions and display the results.
average = average_age(ages)
percentage = diabetes_percentage(diagnoses)
print("average patient age:", round(average, 2), "years")
print("percentage diagnosed with diabetes:", round(percentage, 2), "%")