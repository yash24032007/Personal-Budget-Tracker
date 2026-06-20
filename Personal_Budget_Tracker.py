"""Personal Budget Tracker: Users record income and expenses, categorize 
transactions, and save data."""

def categorize_transactions():
    ask_with = input("Did you do any Withdrawal Transaction ? (yes/no)")
    if ask_with.lower()=='yes':
        with_amount = float(input("Enter the amount of Withrawal Transaction in Rs. : "))
        cash_left = float(input("Enter any amount of this money left with you (in Rs. ): "))
        if with_amount<cash_left:
            with_amount = 0
            cash_left = 0
    else:
        with_amount = 0
        cash_left = 0
    pay = float(input("Enter the amount of Payment Transaction done by you in Rs."))
    ask_invest = input("Did you do any Investment Transaction ? (yes/no)")
    if ask_invest=='yes':
        ask_again = input("Which type of transaction was it : purchase,sell or both (p/s/b)?")
        if ask_again.lower()=='p':
            sell_money = 0
            purchase_money = float(input("Enter the amount of money used in purchase : Rs."))
        elif ask_again.lower()=='s':
            purchase_money = 0
            sell_money = float(input("Enter the amount of money you got in sell : Rs."))
        elif ask_again.lower()=='b':
            purchase_money = float(input("Enter the amount of money used in purchase : Rs."))
            sell_money = float(input("Enter the amount of money you got in sell : Rs."))
        else:
            sell_money = 0
            purchase_money = 0
    else:
        sell_money = 0
        purchase_money = 0
    received_money = float(input("Enter any money other than your income received by you : Rs."))
    return with_amount,cash_left,pay,purchase_money,sell_money,received_money


def ask_the_date():
    date = input("Enter current date in DD/MM/YYYY format : ")
    list_of_date = date.split("/")
    day = int(list_of_date[0])
    month = int(list_of_date[1])
    year = int(list_of_date[2])
    if month==1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12:
        number_of_days = 31
    elif month==4 or month==6 or month==9 or month==11:
        number_of_days = 30

    if year%400==0 or (year%100!=0 and year%4==0) and month==2:
        number_of_days = 29
    elif month==2:
        number_of_days = 28
    return [date,day,month,year,number_of_days]

def name_of_month(month_number):
    if month_number==1:
        month_name = 'January'
    elif month_number==2:
        month_name = 'February'
    elif month_number==3:
        month_name = 'March'
    elif month_number==4:
        month_name = 'April'
    elif month_number==5:
        month_name = 'May'
    elif month_number==6:
        month_name = 'June'
    elif month_number==7:
        month_name = 'July'
    elif month_number==8:
        month_name = 'August'
    elif month_number==9:
        month_name = 'September'
    elif month_number==10:
        month_name = 'October'
    elif month_number==11:
        month_name = 'November'
    elif month_number==12:
        month_name = 'December'
    else:
        month_name =""
    return month_name
        
print("This is your Personal Budget Tracker.")
name = input("Enter your name : ")
list_of_current = ask_the_date()
count_month = 0
total_income = 0
total_expenditure = 0
total_savings = 0
yearly_savings = 0
yearly_expenditure = 0
data_of_the_year = []
data_of_proloss_year = []
print("-"*131)
while list_of_current[2]+count_month<=12:
    income = float(input(f"Enter your income in Rs.(for {name_of_month(list_of_current[2]+count_month)}) : "))
    total_income +=income
    count_day = 0
    total_expenditure = 0
    total_savings = 0
    data_of_the_month = []
    while list_of_current[1]+count_day<=list_of_current[4]:
        data_of_the_day = {}
        ask = input(f"Did you make any transactions/received money other than income on {list_of_current[1]+count_day}/{list_of_current[2]+count_month}/{list_of_current[3]} ?(yes/no) : ")
        count_day+=1
        if ask.lower()=='yes':
            with_amount,cash_left,pay,purchase_money,sell_money,received_money = categorize_transactions()
        elif ask.lower()=='no':
            with_amount = 0
            cash_left = 0
            pay = 0
            purchase_money = 0
            sell_money = 0
            received_money = 0

        else:
            count_day-=1
            print("Invalid response.")
            print("-"*10)
            continue
        print("-"*10)
        total_savings +=sell_money + received_money
        total_expenditure+=with_amount-cash_left + pay+ purchase_money 
        data_of_the_day["Date : "]=str(list_of_current[1]+count_day)+"/"+str(list_of_current[2]+count_month)+"/"+str(list_of_current[3])
        data_of_the_day["Withdrawal Transaction : Rs."]=with_amount
        data_of_the_day["Withdrawal Money Left : Rs."]=cash_left
        data_of_the_day["Payment Transaction : Rs."]=pay
        data_of_the_day["Investment Transaction(Purchase): Rs."]=purchase_money
        data_of_the_day["Investment Transaction(Sell): Rs."]=sell_money
        data_of_the_day["Any Money Received other than income : Rs."]=received_money
        data_of_the_month.append(data_of_the_day)
    print("-"*50)
    total_savings+=income - total_expenditure
    data_of_proloss = {}
    print(f"Total Expenditure in {name_of_month(list_of_current[2]+count_month)} : Rs.{total_expenditure}")
    print(f"Total Savings in {name_of_month(list_of_current[2]+count_month)} : Rs.{total_savings}")
    data_of_proloss[f"Income in {name_of_month(list_of_current[2]+count_month)} : Rs."]=income
    data_of_proloss[f"Total Expenditure in {name_of_month(list_of_current[2]+count_month)} : Rs."]=total_expenditure
    data_of_proloss[f"Total Savings in {name_of_month(list_of_current[2]+count_month)} : Rs."]=total_savings
    yearly_savings+=total_savings
    yearly_expenditure+=total_expenditure
    data_of_the_year.append(data_of_the_month)
    data_of_proloss_year.append(data_of_proloss)
    count_month+=1
    list_of_current[1]=1
    print("-"*100)
print(f"Financial Year {list_of_current[3]} is complete .")
with open(f"{name} - Financial Year {list_of_current[3]}.txt","w") as file:
    data=""
    index_of_data = 0
    for monthly_data in data_of_the_year:
        for day_wise_data in monthly_data:
            for each_and_every_data in day_wise_data:
                data = data + each_and_every_data + f"{day_wise_data[each_and_every_data]}"+"\n"
            data+="-"*10 +"\n"
        for actual_data in data_of_proloss_year[index_of_data]:
            data+=actual_data + str((data_of_proloss_year[index_of_data])[actual_data])+"\n"
        data+="-"*20 +"\n"
        index_of_data +=1
    data+="-"*50 + "\n"
    data+=f"In Financial Year {list_of_current[3]} :-" + "\n"
    data+=f"Total Income : Rs.{total_income}" +"\n"
    data+=f"Total Expenditure : Rs.{yearly_expenditure}" +"\n"
    data+=f"Total Savings : Rs.{yearly_savings}" +"\n"
    data+="-"*50
    file.write(data)
print(f"Your data is saved in '{name} - Financial Year {list_of_current[3]}.txt' file.")
