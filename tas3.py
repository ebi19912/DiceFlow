import random
import matplotlib.pyplot as plt

# تعداد بازیکنان را از کاربر دریافت می‌کنیم
num_players = int(input("Enter The number Of Players: "))
num_rolls = int(input("Enter Your Number of Roll: "))

# یک لیست برای ذخیره اعداد تاس ایجاد می‌کنیم
rolls = []
for i in range(num_rolls):
    rolls.append(random.randint(1, 6))

# برای هر بازیکن یک لیست برای ذخیره نتایج پرتاب تاس ایجاد می کنیم
def get_results(num_players):
    results = []
    for i in range(num_players):
        results.append([])
        results[i].append(random.randint(1, 10))
        current_position = results[i][0]
        while current_position < len(rolls):
            results[i].append(rolls[current_position])
            current_position += results[i][-1]
    return results

# تصویرسازی نمودار اعداد هر بازیکن و نمودار میانگین اعداد
results = get_results(num_players)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

for i in range(num_players):
    ax1.plot(results[i], label=f"Player {i+1}")

ax1.set_xlabel('Steps')
ax1.set_ylabel('Number')
ax1.legend()
ax1.set_title('Numbers for Each Player Over Steps')

average_numbers = []
for i in range(len(rolls)):
    total = sum(results[j][i] for j in range(num_players) if i < len(results[j]))
    average = total / num_players
    average_numbers.append(average)

ax2.plot(average_numbers, label="Average")
ax2.set_xlabel('Steps')
ax2.set_ylabel('Average Number')
ax2.legend()
ax2.set_title('Average Numbers Over Steps')

plt.tight_layout()
plt.show()
