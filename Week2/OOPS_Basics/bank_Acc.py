class Account:
    def __init__(self, acc_holder, acc_no, acc_bal, salary):
        self.acc_holder = acc_holder
        self.acc_no = acc_no
        self.acc_bal = acc_bal
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def display(self):
        print(
            f"Account Holder: {self.acc_holder}, "
            f"Account Number: {self.acc_no}, "
            f"Account Balance: {self.acc_bal}, "
            f"Monthly Salary: {self.salary}, "
            f"Annual Salary: {self.annual_salary()}"
        )

h1 = Account("Jai", 9080, 10000, 20000)
h2 = Account("Irsath", 9081, 20000, 60000)
h3 = Account("Guru", 9082, 30000, 30000)

accounts = [h1, h2, h3]
for account in accounts:
    account.display()