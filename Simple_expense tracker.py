import json
import os

FILE = "expenses.json"

def load_expenses():
    if os.path.exists(FILE):
        with open(FILE,"r") as f:
            return json.load(f)
    return []
def save_expense(expenses):
    with open(FILE,"w") as f:
        json.dump(expenses,f,indent=2)
def add_expense():
    while True:
        amount= float(input("enter Amount"))
        category = input("category:")
        note= input("Note:")

        expenses=load_expenses()
        expenses.append({
            "amount":amount,
            "category":category,
            "note":note
        })
        print(expenses)
        save_expense(expenses)
        print("expenses added")
        more_expense=input("Do you want to add another expense(y/n)?")
        if more_expense=="n":
            break 
def show_expenses():
    expenses= load_expenses()
    if not expenses:
        print("no expense yet.")
        return
    total=0
    for i,e in enumerate(expenses,start=1):
        print(f"{i}. £.{e['amount']} - {e['category']} ({e['note']})")
        total+=e["amount"]
    print(f"\n Total: £{total}")

while True:
    print("\n1.Add expenses")
    print("2.Show expense")
    print("3. Exit")

    choice=input("choose")
    if choice=="1":
        add_expense()
    elif choice=="2":
        show_expenses()
    elif choice=="3":
        break
    else:
        print("invalid choice")