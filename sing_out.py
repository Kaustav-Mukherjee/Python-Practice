queue = [
    ("Annie", "Dancing Queen"),
    ("Allen", "Country Roads"),
    ("Sophia", "Perfect"),
    ("Liam", "Shape of You"),
    ("Emma", "Someone Like You"),
    ("Noah", "Blinding Lights"),
    ("Olivia", "Love Story"),
    ("Ethan", "Believer"),
    ("Mia", "Shallow"),
    ("Lucas", "Counting Stars"),
    ("Ava", "Levitating"),
    ("James", "Let Her Go"),
    ("Isabella", "Photograph"),
    ("Mason", "Stay"),
    ("Charlotte", "Rolling in the Deep"),
    ("Benjamin", "Uptown Funk"),
    ("Amelia", "Flowers"),
    ("Henry", "Take Me to Church"),
    ("Harper", "Bad Romance"),
    ("Daniel", "Bohemian Rhapsody")
]


def show_queue(queue):
    print()
    if len(queue) == 0:
        print('The queue is currently empty.')
    else:
        print(f'Current Queue: ')
        print()
        for index, people in enumerate(queue):
            name, song = people
            print(f'{(index)+1}. {name} - {song}')
        print()
        print("Options: add / next / remove / quit / top")
        
def prompt_for_singer():
    name = input('Name: ').strip().title()
    song = input('Song: ').strip().title()
    return name,song

def add_singer(queue):
    name,song = prompt_for_singer()
    if name == "" or song == "":
        print("OOps! I need to add a name or a song to add someone to the queue.")
        return
    queue.append((name,song))
    print(f"Added {name} & {song} to the queue!")

def next_singer(queue):
    if len(queue) == 0:
        print('Oops! There are no one left to call up.')
        return
    coming_up = queue.pop(0)
    name,song = coming_up
    print()
    print(f'NOW UP: \033[1m{(name).upper()}\033[0m, with the song ~ \033[3m{song}\033[0m') #Those numbers within print are for bold and italics.

def move_to_top(queue):
    if len(queue) <= 1:
        print("You need atleast 2 singers in the queue to move someone to the top.")
        return
    try:
        position = int(input('Enter the position to move: '))
    except ValueError:
        print()
        print('Please enter a number.')
        return
    if position < 1 or position > len(queue):
        print(f'There is no singer at this position{position} ')
        return
    print()
    singer = queue.pop(position - 1)
    queue.insert(0,singer)
    name, song = singer
    print(f'{name} - ({song}) moved to the top of the queue')

def remove_singer(queue):
    name = input('Who do you want to remove? ').strip().title()
    print()
    for singer in queue:
        if singer[0] == name:
            queue.remove(singer)
            print(f'{name} is removed.')
            return
    print(f"{name} is not found in the queue.")


def run_app(queue):
    print("=" * 44)
    print("Welcome to Sing Out: A Karaoke Queue Manager")
    print("=" * 44)

    is_running = True

    while is_running:
        show_queue(queue)
        command = input("> ").lower()

        if command == "quit":
            is_running = False
            print("The queue is closed. Goodnight!")
        elif command == "add":
            add_singer(queue)
        elif command == "remove":
            remove_singer(queue)
        elif command == "next":
            next_singer(queue)
        elif command == "top":
            move_to_top(queue)
        else:
            print(f"Sorry , I don't understand the command, {command}")

run_app(queue)