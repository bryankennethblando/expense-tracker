# Expense Tracker Installment 7: Finished Tracker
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
    print('Made by: Bryan Kenneth Blando | Installment 7')
    print('=' * 40)

def calculate_tax(subtotal, tax_percent):
   return subtotal * (tax_percent / 100) 

def size_message(amount):
    if amount > 200: return '  Huge expense - are you sure?'
    elif amount > 100: return '  Big expense.'
    elif amount > 50: return '  Moderate expense.'
    else: return '  Small expense.'

def ask_number(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print('  Please enter a number, e.g. 4.50')

def load_expenses():
    expenses = []
    try:
        with open('expenses.csv', 'r') as file:
            for line in file:
                cleaned = line.strip()
                if cleaned == '':
                    continue
                parts = cleaned.split(',')
                if len(parts) != 3:
                    continue
                item = parts[0].strip().replace(',', '')
                try:
                    amount = float(parts[1].strip())
                except ValueError:
                    continue
                category = parts[2].strip().lower()
                expenses.append({
                    'item': item,
                    'amount': amount,
                    'category': category,
                })
        print(f'Loaded {len(expenses)} saved expenses.')
    except FileNotFoundError:
        print('No saved expenses yet.')
    return expenses

def save_expenses(expenses):
    with open('expenses.csv', 'w') as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")

def add_expense(expenses):
    item = input('Item? ').strip().replace(',', '')
    amount = ask_number('Amount? ')
    category = input('Category? ').strip().lower()
    expenses.append({
        'item': item,
        'amount': amount,
        'category': category,
    })
    save_expenses(expenses)
    print(size_message(amount))

def show_expenses(expenses):
    if len(expenses) == 0:
        print('No expenses yet.')
    else:
        for index, expense in enumerate(expenses, start=1):
            print(f"  {index}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")

def show_total(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = sum(expense['amount'] for expense in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    if total > budget:
        verdict = f'Over budget by ${total - budget:.2f}!'
    elif total >= 0.90 * budget:
        verdict = f'Careful: only ${budget - total:.2f} left.'
    else:
        verdict = f'Within budget. ${budget - total:.2f} left.'

    print(f'Expenses:\t{count}')
    print(f'Subtotal:\t${subtotal:.2f}')
    print(f'Tax ({tax_percent:.1f}%):\t${tax:.2f}')
    print(f'Grand total:\t${total:.2f}')
    print(verdict)

def main():
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number('Tax rate %? ')
    budget = ask_number('Your budget? ')
    print(f'Welcome, {name}!')

    choice = ''
    while choice != '4':
        print_menu()
        choice = input('Choose 1-4: ').strip()

        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            show_expenses(expenses)
        elif choice == '3':
            show_total(expenses, tax_percent, budget)
        elif choice == '4':
            print_footer(name)
        else:
            print('Please choose 1, 2, 3 or 4.')
main()