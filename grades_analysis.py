import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel("Student_Grades.xlsx")
data = data.dropna()

# average of the three subjects for each student
data["Average"] = data[["Math", "Science", "English"]].mean(axis=1)

print("Students:", len(data))
print("Class average:", round(data["Average"].mean(), 1))
print("Highest average:", round(data["Average"].max(), 1))
print("Lowest average:", round(data["Average"].min(), 1))

fig, ax = plt.subplots(2, 2, figsize=(13, 9))

# 1. how the averages are spread
ax[0, 0].hist(data["Average"], bins=15, color="teal", edgecolor="white")
ax[0, 0].set_title("Distribution of student averages")
ax[0, 0].set_xlabel("Average grade")
ax[0, 0].set_ylabel("Number of students")

# 2. study hours vs math
ax[0, 1].scatter(data["Study_Hours_Week"], data["Math"], color="crimson", alpha=0.6)
ax[0, 1].set_title("Study hours vs Math grade")
ax[0, 1].set_xlabel("Study hours per week")
ax[0, 1].set_ylabel("Math")

# 3. subjects compared
ax[1, 0].boxplot([data["Math"], data["Science"], data["English"]],
                 tick_labels=["Math", "Science", "English"])
ax[1, 0].set_title("Grades by subject")

# 4. average by grade level
data.groupby("Grade_Level")["Average"].mean().plot(kind="barh", ax=ax[1, 1], color="goldenrod")
ax[1, 1].set_title("Average by grade level")
ax[1, 1].set_xlabel("Average grade")

plt.tight_layout()
plt.savefig("grades_charts.png")
plt.show()
