import random
from colorama import init, Fore, Style

init(autoreset=True)

player_score = 0
computer_score = 0
draw_score = 0


def display_grid(grid):
    print()

    def color_symbol(value):
        if value == "A":
            return Fore.GREEN + value + Style.RESET_ALL
        elif value == "B":
            return Fore.BLUE + value + Style.RESET_ALL
        return Fore.YELLOW + value + Style.RESET_ALL

    print(f" {color_symbol(grid[0])} | {color_symbol(grid[1])} | {color_symbol(grid[2])}")
    print(Fore.CYAN + "---+---+---")
    print(f" {color_symbol(grid[3])} | {color_symbol(grid[4])} | {color_symbol(grid[5])}")
    print(Fore.CYAN + "---+---+---")
    print(f" {color_symbol(grid[6])} | {color_symbol(grid[7])} | {color_symbol(grid[8])}")
    print()


def choose_team():
    while True:
        choice = input(
            Fore.GREEN + "Choose your team (A/B): "
        ).upper()

        if choice == "A":
            return "A", "B"
        elif choice == "B":
            return "B", "A"
        else:
            print(Fore.RED + "Please enter A or B.")


def check_winner(grid, symbol):
    winning_patterns = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for pattern in winning_patterns:
        if (
            grid[pattern[0]] == symbol and
            grid[pattern[1]] == symbol and
            grid[pattern[2]] == symbol
        ):
            return True

    return False


def board_complete(grid):
    return all(not cell.isdigit() for cell in grid)


def player_turn(grid, symbol):
    while True:
        try:
            position = int(
                input(Fore.YELLOW + "Choose a position (1-9): ")
            )

            if position not in range(1, 10):
                print(Fore.RED + "Enter a number from 1 to 9.")
                continue

            if not grid[position - 1].isdigit():
                print(Fore.RED + "That position is already occupied.")
                continue

            grid[position - 1] = symbol
            break

        except ValueError:
            print(Fore.RED + "Please enter a valid number.")


def computer_turn(grid, computer_symbol, player_symbol):
    # Try winning move
    for i in range(9):
        if grid[i].isdigit():
            temp_grid = grid.copy()
            temp_grid[i] = computer_symbol

            if check_winner(temp_grid, computer_symbol):
                grid[i] = computer_symbol
                return

    # Block player
    for i in range(9):
        if grid[i].isdigit():
            temp_grid = grid.copy()
            temp_grid[i] = player_symbol

            if check_winner(temp_grid, player_symbol):
                grid[i] = computer_symbol
                return

    # Random move
    available = [i for i in range(9) if grid[i].isdigit()]
    grid[random.choice(available)] = computer_symbol


def play_game():
    global player_score, computer_score, draw_score

    print(Fore.CYAN + "=== GRID CHALLENGE ===")

    username = input(Fore.GREEN + "Enter your player name: ")

    while True:

        grid = [str(i) for i in range(1, 10)]

        player_symbol, computer_symbol = choose_team()

        current_turn = random.choice(["Player", "Computer"])

        print(Fore.MAGENTA + f"\n{current_turn} will start first!\n")

        game_running = True

        while game_running:

            display_grid(grid)

            if current_turn == "Player":

                player_turn(grid, player_symbol)

                if check_winner(grid, player_symbol):
                    display_grid(grid)

                    print(
                        Fore.GREEN +
                        f"🎉 Congratulations {username}! You won!"
                    )

                    player_score += 1
                    game_running = False

                elif board_complete(grid):
                    display_grid(grid)

                    print(Fore.YELLOW + "🤝 The game ended in a draw.")

                    draw_score += 1
                    game_running = False

                else:
                    current_turn = "Computer"

            else:

                print(Fore.BLUE + "Computer is making a move...")

                computer_turn(
                    grid,
                    computer_symbol,
                    player_symbol
                )

                if check_winner(grid, computer_symbol):
                    display_grid(grid)

                    print(Fore.RED + "Computer wins this round!")

                    computer_score += 1
                    game_running = False

                elif board_complete(grid):
                    display_grid(grid)

                    print(Fore.YELLOW + "🤝 The game ended in a draw.")

                    draw_score += 1
                    game_running = False

                else:
                    current_turn = "Player"

        print(Fore.CYAN + "\n===== SCOREBOARD =====")
        print(Fore.GREEN + f"{username}: {player_score}")
        print(Fore.BLUE + f"Computer: {computer_score}")
        print(Fore.YELLOW + f"Draws: {draw_score}")

        replay = input(
            Fore.MAGENTA +
            "\nWould you like to play again? (yes/no): "
        ).lower()

        if replay != "yes":
            print(
                Fore.CYAN +
                "\nThanks for playing Grid Challenge!"
            )
            break


if __name__ == "__main__":
    play_game()