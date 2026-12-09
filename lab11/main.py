import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
# первое задание
charts = "lab11" / Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.plot(days,visitors)
plt.title('Посещения библиотеки за неделю')

plt.savefig(charts / "01_library.png")



# второе задание
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]
plt.ax.bar_label(students)

plt.bar(courses,students)
plt.savefig(charts / "02_courses.png")

