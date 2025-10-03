beaufort_val = int(input())

if beaufort_val <= 2:
    print('Not much wind at all!')
elif beaufort_val <= 5:
    print('A nice refreshing breeze!')
elif beaufort_val <= 7:
    print("It's gusty outside. It would be a good day to fly a kite!")
elif beaufort_val <= 10:
    print("It's *very* windy! Hold on to your hat!")
else:
    print("Seek shelter immediately. Current winds are dangerous!")