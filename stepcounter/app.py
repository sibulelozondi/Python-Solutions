print("PROFITES COUNTER")
daily_target = int(input("What is your daily profits target? "))
current_balance = int(input("How much have you made so far?"))

remaining = daily_target - current_balance
if remaining > 0:
    print(f"You need R{remaining} more money to reach your target!")
else:
    print(f"Congradulations! You have exceeded your target by R{-remaining}!")