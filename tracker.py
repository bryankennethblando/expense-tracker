# Expense Tracker Installment 6: every job a function
# Author: Bryan Kenneth Blando

def print_banner():
    print('=' * 40) 
    print('EXPENSE TRACKER'.center(40))
    print('Know where your money goes.'.center(40))
    print('=' * 40)

def print_menu():
    print('\nMAIN MENU')
    print(' [1] Add an expense')
    print(' [2] View all expenses')
    print(' [3] Show total spent')
    print(' [4] Exit\n')

def print_footer(name):
    print(f'Goodbye, {name}!')
    print('-' * 40)
    print('Made by: Bryan Kenneth Blando | Installment 6')
    print('=' * 40)

def calculate_tax(subtotal, tax_percent):
   return subtotal * (tax_percent / 100) 

def size_message(amount):
    if amount > 200: return 'Huge expense - are you sure?'
    elif amount > 100: return 'Big expense.'
    elif amount > 50: return 'Moderate expense.'
    else: return 'Small expense.'

def add_expense(expenses):
    item = input('Item? ')
    amount = float(input('Amount? '))
    category = input('Category? ')
    expenses.append({
        'item': item,
        'amount': amount,
        'category': category
    })
    print(size_message(amount))

def show_expenses(expenses):
    if len(expenses) == 0:
        print('No expenses yet.')
    else:
        for index, expense in enumerate(expenses, start=1):
            print(f"{index}. {expense['item']} ({expense['category']}):\t${expense['amount']}")

def show_total(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = sum(expense['amount'] for expense in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    if total > budget:
        verdict = f'Over budget by ${total - budget}!'
    elif total >= 0.90 * budget:
        verdict = f'Careful: only ${budget - total} left.'
    else:
        verdict = f'Within budget. ${budget - total} left.'

    print(f'Expenses:\t{count}')
    print(f'Subtotal:\t${subtotal}')
    print(f'Tax ({tax_percent}%):\t${tax}')
    print(f'Grand total:\t${total}')
    print(verdict)

def main():
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input('Tax Rate %? '))
    budget = float(input('Your budget? '))
    print(f'Welcome, {name}!')

    expenses = []
    choice = 0
    while choice != 4:
        print_menu()
        choice = int(input('Choose 1-4: '))

        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            show_expenses(expenses)
        elif choice == 3:
            show_total(expenses, tax_percent, budget)
        elif choice == 4:
            print_footer(name)
        else:
            print('Please choose 1, 2, 3 or 4.')

main()