import random
import matplotlib.pyplot as plt

# تعداد بازیکنان را از کاربر دریافت می‌کنیم
num_players = int(input("Enter The number Of Players: "))

# یک لیست برای ذخیره اعداد تاس ایجاد می کنیم
rolls = []
for i in range(300):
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

# نتایج را برای هر بازیکن چاپ می کنیم
results = get_results(num_players)
for i in range(num_players):
    print(f"Player {i+1} results: ", end="")
    for result in results[i]:
        print(result, end=" ")
    print('\n')

# تعداد گام‌های هر بازیکن را ذخیره کنید
step_counts = [len(player_results) - 1 for player_results in results]

# تعداد بازیکنان را ایجاد کنید
players = [f"Player {i+1}" for i in range(num_players)]

# تعداد گام‌هایی که شبیه هم می‌شوند را پیدا کنید
similar_step = None
for i in range(1, min(step_counts)):
    similar = all(step[i] == step[i-1] for step in results)
    if similar:
        similar_step = i
        break

if similar_step is not None:
    print(f"The numbers became similar at step {similar_step}.")
else:
    print("The numbers did not become similar.")

# نمودار تعداد گام‌ها
plt.bar(players, step_counts)
plt.xlabel('Players')
plt.ylabel('Number of Steps')
plt.title('Number of Steps for Each Player')
plt.show()
