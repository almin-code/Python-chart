import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wen", "Thu", "Fri", "Sat", "San"]
weather = [-25, -15, -5, 0, 25, 15, 5]
plt.title("Weather chart")

hottest_day = 0
for day in weather:
    if day > hottest_day:
        hottest_day = day

hottest_day_position = weather.index(hottest_day)
hottest_day_week = days[hottest_day_position]



plt.plot(days, weather)
plt.annotate("Hottest day", xy=(hottest_day_week, hottest_day), xytext=(hottest_day_week, hottest_day))
plt.scatter(hottest_day_week, hottest_day, s=15 ,zorder=10)

plt.legend()
plt.grid(True)

plt.show()