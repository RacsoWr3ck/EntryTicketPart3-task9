import pickle

def display_menu():
    print(f'\n{"-"*4} Menu {"-"*4}')
    menu_tuple = ("1) Add suspect",
                 "2) Add accomplice",
                 "3) Display all suspects",
                 "4) Find potential accomplices",
                 "E) Exit")
    print(*menu_tuple, sep="\n")
    
def display_suspect(suspect, graph):
    accomplice = graph.get(suspect)
    if not accomplice:
        print(f'{suspect}:')
    else: 
        print(f'{suspect}:')
        for a in sorted(accomplice):
            print(f'    {a}')

def display_all_suspects(graph):
    print(f'\n{"-"*4} All suspects {"-"*4}')
    for suspect, accomplice in graph.items():
        if not accomplice:
            print(f'{suspect}: ')
        else:
            print(f'{suspect}:')
            for a in sorted(accomplice):
                print(f'    {a}')

def find_potential_accomplices(suspect, graph):
    direct_accomplices = graph.get(suspect)

    friends_of_friends = set()
    for accomplice in direct_accomplices:
        friends_of_friends.update(graph.get(accomplice, set()))

    friends_of_friends.discard(suspect)
    friends_of_friends -= direct_accomplices

    return {suspect: friends_of_friends}


def display_potential_accomplices(suspect, graph):
    print(f'\n---- Potential accomplices ----')
    print(f'Already known accomplices:')
    display_suspect(suspect, graph)
    
    print(f'\nPotential new accomplices:')
    potential_sus_graph = find_potential_accomplices(suspect, graph)
    print(f'{suspect}:')
    for name in sorted(potential_sus_graph.get(suspect, set())):
        print(f'    {name}')

def load_from_file(filename):
    with open(filename, 'rb') as f:
        return pickle.load(f)


def save_to_file(graph, filename):
    with open(filename, 'wb') as f:
        pickle.dump(graph, f)


def main():
    current_graph = {}
    print(f'{"-"*4} Criminals and their accomplices {"-"*4}\n')

    try:
        graph_file = input("Enter path to graph file: ")
        current_graph = load_from_file(graph_file)
    except IOError:
        print("\n\n*** File not found. Starting with empty graph. ***\n")
    else:
        print("\n\n*** Graph loaded from file. ***\n")

    
    display_menu()
    menu_choice = input("\nEnter your choice: ").upper()

    while menu_choice != 'E':
        if menu_choice == '1':
            suspect_name = input("Enter suspect name: ")
            current_graph[suspect_name] = set()
            save_to_file(current_graph, graph_file)
        elif menu_choice == '2':
            suspect_name = input("Enter suspect name: ")
            accomplice_name = input("Enter accomplice name: ")

            if suspect_name in current_graph and accomplice_name in current_graph:
                current_graph[suspect_name].add(accomplice_name)
                current_graph[accomplice_name].add(suspect_name)
                save_to_file(current_graph, graph_file)
            else:
                if suspect_name not in current_graph:
                    print(f'Missing: {suspect_name}')
                if accomplice_name not in current_graph:
                    print(f'Missing: {accomplice_name}')

        elif menu_choice == '3':
           display_all_suspects(current_graph)
        elif menu_choice == '4':
            suspect_name = input("Enter suspect name: ")
            if suspect_name in current_graph:
                display_potential_accomplices(suspect_name, current_graph)
            else:
                print("That suspect does not exist.\n")
        else:
            print("That is not a valid menu option")

        display_menu()
        menu_choice = input("\nEnter your choice: ").upper()


if __name__ == '__main__':
    main()