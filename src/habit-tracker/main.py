from pathlib import Path
from typing import List, Optional

from models import Habit
from storage import load_habits, save_habits


DATA_FILE = Path(__file__).with_name("habits.json")


def print_menu() -> None:
	print("\nHabit Tracker")
	print("1. Add new habit")
	print("2. Mark habit as done today")
	print("3. View all habits with streaks")
	print("4. Delete habit")
	print("5. Exit")


def list_habits(habits: List[Habit]) -> None:
	if not habits:
		print("No habits yet.")
		return

	for index, habit in enumerate(habits, start=1):
		print(
			f"{index}. {habit.name} | Streak: {habit.get_streak()} | Total: {habit.get_total_completions()}"
		)


def select_habit_index(habits: List[Habit], action_label: str) -> Optional[int]:
	if not habits:
		print("No habits available.")
		return None

	list_habits(habits)
	choice = input(f"Choose a habit number to {action_label}: ").strip()
	if not choice.isdigit():
		print("Please enter a valid number.")
		return None

	index = int(choice) - 1
	if index < 0 or index >= len(habits):
		print("Habit number is out of range.")
		return None

	return index


def add_habit(habits: List[Habit]) -> None:
	name = input("Enter new habit name: ").strip()
	if not name:
		print("Habit name cannot be empty.")
		return

	habits.append(Habit(name))
	print(f"Added habit: {name}")


def mark_habit_done(habits: List[Habit]) -> None:
	index = select_habit_index(habits, "mark as done")
	if index is None:
		return

	habit = habits[index]
	before = habit.get_total_completions()
	habit.mark_done()
	after = habit.get_total_completions()

	if after == before:
		print(f"{habit.name} was already marked done today.")
	else:
		print(f"Marked {habit.name} as done today.")


def delete_habit(habits: List[Habit]) -> None:
	index = select_habit_index(habits, "delete")
	if index is None:
		return

	deleted = habits.pop(index)
	print(f"Deleted habit: {deleted.name}")


def main() -> None:
	habits = load_habits(DATA_FILE)

	while True:
		print_menu()
		choice = input("Choose an option (1-5): ").strip()

		if choice == "1":
			add_habit(habits)
			save_habits(habits, DATA_FILE)
		elif choice == "2":
			mark_habit_done(habits)
			save_habits(habits, DATA_FILE)
		elif choice == "3":
			list_habits(habits)
		elif choice == "4":
			delete_habit(habits)
			save_habits(habits, DATA_FILE)
		elif choice == "5":
			save_habits(habits, DATA_FILE)
			print("Goodbye!")
			break
		else:
			print("Invalid option. Please choose a number from 1 to 5.")


if __name__ == "__main__":
	main()
