import random

word_bank = word_bank = [
    ("standup", "Every morning, our fifteen-minute ____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a ____ error."),
    ("debug", "I spent four hours trying to ____ my code. Turns out it was a missing comma."),
    ("deploy", "It's Friday at 5pm, definitely the best time to ____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I have low ________."),
    ("meeting", "That ninety-minute ____ could have been an email."),
    ("deadline", "Of course we'll hit the ____! We only need another three extensions."),
    ("backup", "We finally made a ____ of everything, the day after the laptop died."),
    ("server", "I'm getting a 500 error, which means the ____ is down again."),
    ("prototype", "It's just an early ____ , so please ignore that clicking anywhere crashes it"),

    ("algorithm", "The ____ decides the exact steps a program follows to solve a problem."),
    ("variable", "I stored the user's age inside a ____ called age."),
    ("function", "Instead of repeating the same code, I created a reusable ____ ."),
    ("loop", "My program keeps repeating the same task because I forgot to stop the ____ ."),
    ("string", "Hello World is a text value, also known as a ____ ."),
    ("integer", "The number 42 is a whole number, also known as an ____ ."),
    ("boolean", "The value can only be True or False because it is a ____ ."),
    ("array", "I stored all five student marks inside a single ____ ."),
    ("dictionary", "I used key-value pairs to store the student's name and age in a ____ ."),
    ("tuple", "Unlike a list, this Python collection cannot be changed after creation. It's a ____ ."),

    ("compiler", "This program translates source code into machine-readable instructions. It's a ____ ."),
    ("interpreter", "Python executes your code line by line using an ____ ."),
    ("framework", "Instead of building everything from scratch, developers use a software ____ ."),
    ("library", "I imported a collection of prewritten code to save time, using a ____ ."),
    ("repository", "All the project files and version history are stored in a Git ____ ."),
    ("commit", "I saved my latest changes to Git with a single ____ ."),
    ("branch", "I created a separate ____ to work on a new feature without breaking the main code."),
    ("merge", "After finishing the feature, I had to ____ my branch into main."),
    ("conflict", "Two developers edited the same lines, and Git couldn't automatically combine them. It's a merge ____ ."),
    ("rollback", "The new update broke production, so we had to ____ to the previous version."),

    ("frontend", "The buttons, layouts, and pages users see belong to the ____ of a website."),
    ("backend", "Authentication, databases, and server logic usually belong to the ____ ."),
    ("database", "All the customer records are organized and stored in a ____ ."),
    ("query", "I asked the database for all employees earning more than 50,000 using a SQL ____ ."),
    ("schema", "Before creating tables, I designed the database ____ ."),
    ("table", "Rows and columns are used to organize data inside a database ____ ."),
    ("column", "The employee table stores names in one vertical field called a ____ ."),
    ("primarykey", "Each row has a unique identifier called a ____ ."),
    ("foreignkey", "This field connects one database table to another using a ____ ."),
    ("join", "I combined customer data with order data using a SQL ____ ."),

    ("python", "The programming language famous for its readable syntax and snake_case is ____ ."),
    ("javascript", "The language that makes most websites interactive is ____ ."),
    ("html", "The standard markup language used to structure web pages is ____ ."),
    ("css", "I changed the font, spacing, and colors of my website using ____ ."),
    ("sql", "I use ____ to retrieve and manipulate data stored in relational databases."),
    ("terminal", "Instead of clicking buttons, I ran the command directly in the ____ ."),
    ("command", "I typed a single ____ to install the package."),
    ("package", "I installed a reusable collection of code from the package manager."),
    ("dependency", "My project won't run because a required external ____ is missing."),
    ("virtualenv", "I created an isolated Python environment to avoid package conflicts using a ____ ."),

    ("api", "My application gets weather information from an external service through an ____ ."),
    ("endpoint", "The specific URL where my application requests data is called an ____ ."),
    ("request", "The browser sends an HTTP ____ to the server asking for information."),
    ("response", "After processing the request, the server sends back an HTTP ____ ."),
    ("json", "The API returned structured data using curly braces and key-value pairs in ____ format."),
    ("token", "The API gave me a secret access credential called an authentication ____ ."),
    ("authentication", "The system checks whether you really are who you claim to be through ____ ."),
    ("authorization", "Logging in is not enough; the system also checks what you're allowed to do through ____ ."),
    ("session", "The website remembers your login while you browse using a user ____ ."),
    ("cookie", "The browser stores a small piece of website data called a ____ ."),

    ("cloud", "Instead of storing everything on my own computer, I uploaded it to the ____ ."),
    ("hosting", "My website is ready, but I still need a platform for ____ it online."),
    ("domain", "People can visit my website using its memorable name instead of an IP address, thanks to its ____ ."),
    ("localhost", "I tested the website on my own machine using ____ before making it public."),
    ("port", "The server is listening on a specific network ____ to receive connections."),
    ("firewall", "This security system blocks suspicious incoming and outgoing network traffic. It's a ____ ."),
    ("router", "The device that forwards internet traffic between networks is a ____ ."),
    ("packet", "Data travels across a network in small chunks called a ____ ."),
    ("latency", "The video call keeps freezing because there's too much network ____ ."),
    ("ping", "I used the ____ command to check whether another computer was reachable on the network."),

    ("malware", "The suspicious software secretly damages or steals data. It's called ____ ."),
    ("phishing", "The fake bank email tried to trick me into entering my password. That's ____ ."),
    ("ransomware", "The hacker encrypted all my files and demanded payment. It was a ____ attack."),
    ("encryption", "I converted readable data into unreadable text to protect it using ____ ."),
    ("password", "Please don't use your birthday as your account ____ ."),
    ("firewall", "A security system monitors and filters network connections to block unauthorized access. It's a ____ ."),
    ("antivirus", "I installed software that scans my computer for malicious programs, an ____ ."),
    ("breach", "Millions of customer records were exposed after the company suffered a data ____ ."),
    ("vulnerability", "The outdated software contains a security weakness known as a ____ ."),
    ("patch", "The company released a security ____ to fix the recently discovered bug."),

    ("analytics", "I studied the numbers to discover patterns and insights using data ____ ."),
    ("dashboard", "The manager wants all the KPIs displayed on one interactive ____ ."),
    ("dataset", "Before starting the analysis, I downloaded the complete ____ of sales records."),
    ("visualization", "A chart or graph that makes data easier to understand is a data ____ ."),
    ("metric", "We measured customer retention using a specific performance ____ ."),
    ("insight", "After studying the report, I discovered something useful that changed our strategy. It was an ____ ."),
    ("forecast", "Based on previous sales, the analyst predicted next month's revenue using a ____ ."),
    ("outlier", "One transaction was unusually large compared to all the others. It was an ____ ."),
    ("trend", "Sales have increased steadily for six months, revealing an upward ____ ."),
    ("filter", "I only wanted to see records from Kolkata, so I applied a data ____ ."),

    ("spreadsheet", "I organized the budget into rows and columns using a ____ ."),
    ("formula", "Instead of calculating totals manually, I entered an Excel ____ ."),
    ("pivot", "I summarized thousands of sales records using a table that lets me rearrange fields, called a ____ table."),
    ("automation", "The repetitive task now happens automatically without human intervention, thanks to ____ ."),
    ("workflow", "From receiving a request to delivering the result, the complete sequence of steps is called a ____ ."),
    ("productivity", "Completing more work in less time without sacrificing quality improves ____ ."),
    ("feedback", "My manager reviewed the presentation and gave me some useful ____ ."),
    ("collaboration", "Two designers and three developers worked together on the project through ____ ."),
    ("priority", "The urgent bug fix is more important than the new feature, so it has higher ____ ."),
    ("overtime", "I stayed at the office two hours past my shift. Apparently, that's called ____ .")
]

print("~"*60)
print()
print('     Welcome to Jargon Jumble!')
print('     Unscramble the words and guess the correct jargon!')
print()
print("~"*60)

TOTAL_ROUNDS = 10
round_num = 1
used = []
score = 0

while round_num <= TOTAL_ROUNDS:
    print(f"\nRound {round_num} of {TOTAL_ROUNDS}")
    word, hint = random.choice(word_bank)

    while (word, hint) in used:
        word, hint = random.choice(word_bank)

    used.append((word, hint))
    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters)
    print()
    print(f"Scrambled word: {(scrambled_word.upper())}")
    print()

    guess = input("Guess the word (or type 'hint' / 'skip' / 'quit'): ").strip().lower()
    print()

    if guess == 'hint':
        print(f'Hint: {hint}')
        guess = input("Your guess (or skip / quit): ").strip().lower()
        print()
        score -= 1  # Deduct a point for using a hint


    if guess == 'quit':
        print("Thanks for playing!")
        break
    elif guess == 'skip':
        print(f'Skipped! The correct word was: {word}')
    elif guess == word:
        print('Correct! Well done.')
        score += 2  # Add 2 points for each correct guess
    else:
        print(f'Sorry, The correct word was: {word}')

    round_num += 1


print("~"*60)
print()
print("Game Over!")
print(f'Your final score is: {score} out of {TOTAL_ROUNDS}')
if score == TOTAL_ROUNDS:
    print("Excellent! You are a jargon master!")
elif score == TOTAL_ROUNDS - 1:
    print("Near perfect, only one failing test.")
elif score >= TOTAL_ROUNDS // 2:
    print("Good job! You know your jargon.")
else:
    print("Better luck next time! Keep practicing your jargon.")    
print()
print("~"*60)


