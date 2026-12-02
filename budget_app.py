'''
Build a Budget App
In this lab, you will build a simple budget app that tracks spending in different categories and can show the relative spending percentage on a graph.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

You should have a Category class that accepts a name as the argument.

The Category class should have an instance attribute ledger that is a list, and contains the list of transactions.

The Category class should have the following methods:

A deposit method that accepts an amount and an optional description. If no description is given, it should default to an empty string. The method should append an object to the ledger list in the form of {'amount': amount, 'description': description}.
A withdraw method that accepts an amount and an optional description (default to an empty string). The method should store in ledger the amount passed in as a negative number, and should return True if the withdrawal succeeded and False otherwise.
A get_balance method that returns the current category balance based on ledger.
A transfer method that accepts an amount and another Category instance, withdraws the amount with description Transfer to [Destination], deposits it into the other category with description Transfer from [Source], where [Destination] and [Source] should be replaced by the name of destination and source categories. The method should return True when the transfer is successful, and False otherwise.
A check_funds method that accepts an amount and returns False if it exceeds the balance or True otherwise. This method must be used by both the withdraw and transfer methods.
When a Category object is printed, it should:

Display a title line of 30 characters with the category name centered between * characters.
List each ledger entry with up to 23 characters of its description left-aligned and the amount right-aligned (two decimal places, max 7 characters).
Show a final line Total: [balance], where [balance] should be replaced by the category total.
Here is an example usage:

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food)
And here is an example of the output:

*************Food*************
initial deposit        1000.00
groceries               -10.15
restaurant and more foo -15.89
Transfer to Clothing    -50.00
Total: 923.96
You should have a function outside the Category class named create_spend_chart(categories) that takes a list of categories and returns a bar-chart string. To build the chart:

Start with the title Percentage spent by category.
Calculate percentages from withdrawals only and not from deposits. The percentage should be the percentage of the amount spent for each category to the total spent for all categories (rounded down to the nearest 10).
Label the y-axis from 100 down to 0 in steps of 10.
Use o characters for the bars.
Include a horizontal line two spaces past the last bar.
Write category names vertically below the bar.
This function will be tested with up to four categories.

Make sure to match the spacing of the example output exactly:

Percentage spent by category
100|          
 90|          
 80|          
 70|          
 60| o        
 50| o        
 40| o        
 30| o        
 20| o  o     
 10| o  o  o  
  0| o  o  o  
    ----------
     F  C  A  
     o  l  u  
     o  o  t  
     d  t  o  
        h     
        i     
        n     
        g     
Note: Open the browser console with F12 to see more verbose output of the tests.

Tests:
Waiting:1. The deposit method should create a specific object in the ledger instance variable.
Waiting:2. Calling the deposit method with no description should create a blank description.
Waiting:3. The withdraw method should create a specific object in the ledger instance variable.
Waiting:4. Calling the withdraw method with no description should create a blank description.
Waiting:5. The withdraw method should return True if the withdrawal took place.
Waiting:6. After calling food.deposit(900, 'deposit') and food.withdraw(45.67, 'milk, cereal, eggs, bacon, bread'), food.get_balance() should return 854.33.
Waiting:7. Calling the transfer method on a category object should create a specific ledger item in that category object.
Waiting:8. The transfer method should return True if the transfer took place.
Waiting:9. Calling transfer on a category object should reduce the balance in the category object.
Waiting:10. The transfer method should increase the balance of the category object passed as its argument.
Waiting:11. The transfer method should create a specific ledger item in the category object passed as its argument.
Waiting:12. The check_funds method should return False if the amount passed to the method is greater than the category balance.
Waiting:13. The check_funds method should return True if the amount passed to the method is not greater than the category balance.
Waiting:14. The withdraw method should return False if the withdrawal didn't take place.
Waiting:15. The transfer method should return False if the transfer didn't take place.
Waiting:16. Printing a Category instance should give a different string representation of the object.
Waiting:17. The title at the top of the create_spend_chart chart should say Percentage spent by category.
Waiting:18. The create_spend_chart chart should have correct percentages down the left side.
Waiting:19. The height of each bar on the create_spend_chart chart should be rounded down to the nearest 10.
Waiting:20. create_spend_chart should count withdrawals made by transfer as spending.
Waiting:21. Each line in the create_spend_chart chart should have the same length. Bars for different categories should be separated by two spaces, with two additional spaces after the final bar.
Waiting:22. create_spend_chart should correctly show a horizontal line below the bars, using three - characters for each category and extending two characters past the final bar.
Waiting:23. The create_spend_chart chart should not have a newline character at the end.
Waiting:24. The create_spend_chart chart should have each category name written vertically below the bar. Each line should have the same length, each category should be separated by two spaces, with two additional spaces after the final category.
Waiting:25. create_spend_chart should return a different chart representation. Check that all spacing is exact. Open your browser console with F12 for more details.
'''

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def withdraw(self, amount, description=''):
        if not self.check_funds(amount):
            return False
        self.ledger.append({'amount': -amount, 'description': description})
        return True

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, f'Transfer to {category.name}')
        category.deposit(amount, f'Transfer from {self.name}')
        return True

    def __str__(self):
        title = f'{self.name:*^30}\n'
        lines = []
        for item in self.ledger:
            desc = item['description'][:23]
            amt = f"{item['amount']:>7.2f}"
            lines.append(f'{desc:<23}{amt}')
        total = f'Total: {self.get_balance():.2f}'
        return title + '\n'.join(lines) + '\n' + total


def create_spend_chart(categories):
    spent = []
    for category in categories:
        cat_spent = sum(
            -item['amount']
            for item in category.ledger
            if item['amount'] < 0
        )
        spent.append(cat_spent)

    total_spent = sum(spent)
    percentages = []
    for amount in spent:
        pct = int((amount / total_spent) * 100) if total_spent > 0 else 0
        percentages.append((pct // 10) * 10)

    lines = ['Percentage spent by category']
    for level in range(100, -1, -10):
        row = f'{level:>3}|'
        for pct in percentages:
            row += ' o ' if pct >= level else '   '
        row += ' '
        lines.append(row)

    dashes = '-' * (3 * len(categories) + 1)
    lines.append('    ' + dashes)

    max_len = max((len(cat.name) for cat in categories), default=0)
    for i in range(max_len):
        row = '    '
        for cat in categories:
            ch = cat.name[i] if i < len(cat.name) else ' '
            row += f' {ch} '
        row += ' '
        lines.append(row)

    return '\n'.join(lines)