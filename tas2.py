import random
n=[]
num_simulate=int(input('Enter Number of Simulate :'))
#تعداد بازیکنان را از کاربر دریافت می کنیم
num_players = int(input("Enter The number Of Players: "))
for numsumulate in range(num_simulate):
#    یک لیست برای ذخیره اعداد تاس ایجاد می کنیم
  rolls = []
  for i in range(300):
      rolls.append(random.randint(1, 6))

 #   برای هر بازیکن یک لیست برای ذخیره نتایج پرتاب تاس ایجاد می کنیم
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
#  نتایج را برای هر بازیکن چاپ می کنیم
  results = get_results(num_players)
  for i in range(num_players):
      print(f"Player {i+1} results: ", end="")
      for result in results[i]: 
          print(result , end=" ")
      print('\n')



""" 
   # محاسبه تعداد گام‌ها تا تساوی اعداد
  def calculate_steps_to_match(results):
      steps = 0
      while True:
          steps+=1
          first_result=results[0][steps]
          match=True
          for player_results in results:
              if player_results[steps]!=first_result:
                  match=False
                  break
              if match==True:
                  break
              return steps
 """


    def calculate_steps_to_match(results):
        steps = 0
        while steps < len(results[0]):
            first_result = results[0][steps]
            match = True
            for player_results in results:
                if steps >= len(player_results) or player_results[steps] != first_result:
                    match = False
                    break
            if match:
                break
            steps += 1
        return steps
    steps_to_match = calculate_steps_to_match(results)
    n.append(steps_to_match)
    print(f"Number of steps to match all players: {steps_to_match} \n")
print('list of steps:',n)
