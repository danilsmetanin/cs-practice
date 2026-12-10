import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)


def save_chart(fig, filename):
    fig.tight_layout()
    fig.savefig(charts / filename, dpi=150)
    plt.close(fig)


# Задание 1. Посещения библиотеки
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(days, visitors, marker="o", linewidth=2, color="#2a6f97")
ax.set_title("Посещения библиотеки за неделю")
ax.set_xlabel("День недели")
ax.set_ylabel("Посетители, чел.")
ax.grid(True, linestyle="--", alpha=0.6)
save_chart(fig, "01_library.png")

# Задание 2. Выбор факультативов
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.bar(courses, students, color="#e07a5f", width=0.6)
ax.bar_label(bars, padding=2)
ax.set_ylim(0, 40)
ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.grid(axis="y", linestyle="--", alpha=0.6)
save_chart(fig, "02_courses.png")

# Задание 3. Время на дорогу
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.hist(travel_minutes, bins=6, color="#81b29a", edgecolor="white")
ax.set_title("Время на дорогу до университета")
ax.set_xlabel("Время, мин")
ax.set_ylabel("Число студентов")
ax.grid(axis="y", linestyle="--", alpha=0.6)
save_chart(fig, "03_travel_time.png")

# Задание 4. Подготовка и тест
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter(study_hours, test_score, s=70, alpha=0.7, color="#3d405b")
ax.set_title("Подготовка и результат теста")
ax.set_xlabel("Подготовка, часы")
ax.set_ylabel("Баллы")
ax.grid(True, linestyle="--", alpha=0.6)
save_chart(fig, "04_study_score.png")

# Задание 5. Две панели
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].plot(days, visitors, marker="o", linewidth=2, color="#2a6f97")
axes[0].set_title("Посещения библиотеки")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].grid(True, linestyle="--", alpha=0.6)

bars = axes[1].bar(courses, students, color="#e07a5f", width=0.6)
axes[1].bar_label(bars, padding=2)
axes[1].set_ylim(0, 40)
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].grid(axis="y", linestyle="--", alpha=0.6)

fig.suptitle("Данные студенческого кампуса")
save_chart(fig, "05_two_panels.png")

print("Готово: пять графиков сохранены в папке charts.")
