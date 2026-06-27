"""
1. ATM Withdrawal System
   - Enter account balance and withdrawal amount.
   - Check if sufficient balance is available.
   - Display updated balance or insufficient balance message.
"""
acc_balance=18000
withdrawel_amt=15000
if acc_balance>withdrawel_amt:
    balance=acc_balance-withdrawel_amt
    print(balance)
elif acc_balance<withdrawel_amt:
   print("insufficient balance")
