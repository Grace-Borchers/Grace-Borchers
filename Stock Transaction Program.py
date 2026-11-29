# Grace Borchers
# Chapter 3 Homework
# 9/14/2025
# This program calculates stock transactions
# Developed using IDLE

# Variables

number_of_shares = int(input("Enter the number of shares purchased:"))
amount_per_share = float(input("Enter the purchase price per share:"))
number_of_shares_sold = number_of_shares

print("")

# Equations Purchasing:
amount_paid_for_stock = number_of_shares * amount_per_share
purchased_commission = amount_paid_for_stock * 0.03
balance_of_purchase = amount_paid_for_stock + purchased_commission

#Print Equations Purchasing
print(f'Amount paid for the stock:   {amount_paid_for_stock:.2f}')
print(f'Plus Purchase Commission:    {purchased_commission:.2f}')
print("                         -------------------------")
print(f'Balance of Purchase:       {balance_of_purchase:.2f}')
print("")
#Equations for Selling
selling_price_of_share = float(input("Enter the selling price per share:"))
price_stock_sold_for = number_of_shares_sold * selling_price_of_share
selling_stock_commission = price_stock_sold_for * 0.03
balance_of_sale = price_stock_sold_for - selling_stock_commission
profit_or_loss = balance_of_purchase - balance_of_sale

print(f'Amount stock was sold for:  {price_stock_sold_for:.2f}')
print(f'Less sales commission:      {selling_stock_commission:.2f}')
print("                          ----------------------")
print(f'Balance of Sale:            {balance_of_sale:.2f}')

print(f'Profit or Loss:             {profit_or_loss:.2f}')
