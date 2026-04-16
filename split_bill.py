def show_menu():
    print("\n=== Split Bill ===")
    print("1. Add member")
    print("2. Add expense")
    print("3. Show balances")
    print("4. Settle up")
    print("5. Exit")

def add_member(members):
    name = input("Enter member name: ").strip()
    if name in members:
        print(f"{name} is already in the group.")
    else:
        members.append(name)
        print(f"{name} added!")

def add_expense(members, expenses):
    if len(members) < 2:
        print("Please add at least 2 members first.")
        return

    print(f"Current members: {', '.join(members)}")

    payer = input("Who paid? ").strip()
    if payer not in members:
        print(f"{payer} is not in the group.")
        return

    try:
        amount = float(input("How much? $"))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    print("Who splits this expense? (press Enter to include everyone)")
    participants_input = input("Enter names separated by comma, or press Enter: ").strip()

    if participants_input == "":
        participants = members[:]
    else:
        participants = [p.strip() for p in participants_input.split(",")]
        for p in participants:
            if p not in members:
                print(f"{p} is not in the group.")
                return

    expenses.append({
        "payer": payer,
        "amount": amount,
        "participants": participants
    })
    print(f"Expense of ${amount:.2f} paid by {payer} recorded!")

def calculate_balances(members, expenses):
    balance = {m: 0.0 for m in members}
    for e in expenses:
        share = e["amount"] / len(e["participants"])
        balance[e["payer"]] += e["amount"]
        for p in e["participants"]:
            balance[p] -= share
    return balance

def show_balances(members, expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    balance = calculate_balances(members, expenses)
    print("\n--- Current Balances ---")
    for member, amount in balance.items():
        if amount > 0:
            print(f"{member}: +${amount:.2f} (is owed)")
        elif amount < 0:
            print(f"{member}: -${abs(amount):.2f} (owes)")
        else:
            print(f"{member}: $0.00 (settled)")

def settle_up(members, expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    balance = calculate_balances(members, expenses)

    # Separate into who owes and who is owed
    owes = {m: -b for m, b in balance.items() if b < -0.001}
    owed = {m: b for m, b in balance.items() if b > 0.001}

    if not owes:
        print("Everyone is settled up!")
        return

    print("\n--- Settle Up ---")
    owes_list = sorted(owes.items(), key=lambda x: x[1], reverse=True)
    owed_list = sorted(owed.items(), key=lambda x: x[1], reverse=True)

    i, j = 0, 0
    while i < len(owes_list) and j < len(owed_list):
        debtor, debt = owes_list[i]
        creditor, credit = owed_list[j]

        payment = min(debt, credit)
        print(f"{debtor} pays {creditor} ${payment:.2f}")

        owes_list[i] = (debtor, debt - payment)
        owed_list[j] = (creditor, credit - payment)

        if owes_list[i][1] < 0.001:
            i += 1
        if owed_list[j][1] < 0.001:
            j += 1

def main():
    members = []
    expenses = []

    print("Welcome to Split Bill!")

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_member(members)
        elif choice == "2":
            add_expense(members, expenses)
        elif choice == "3":
            show_balances(members, expenses)
        elif choice == "4":
            settle_up(members, expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")

if __name__ == "__main__":
    main()
