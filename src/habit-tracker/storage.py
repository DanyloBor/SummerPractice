import json
from pathlib import Path
from typing import List, Union

from models import Habit


PathLike = Union[str, Path]


def _habit_to_dict(habit: Habit) -> dict:
	return {
		"name": habit.name,
		"created_date": habit.created_date.isoformat(),
		"completion_dates": [d.isoformat() for d in habit.completion_dates],
	}


def save_habits(habits: List[Habit], file_path: PathLike) -> None:
	path = Path(file_path)
	path.parent.mkdir(parents=True, exist_ok=True)

	data = [_habit_to_dict(habit) for habit in habits]
	with path.open("w", encoding="utf-8") as file:
		json.dump(data, file, ensure_ascii=False, indent=2)


def load_habits(file_path: PathLike) -> List[Habit]:
	path = Path(file_path)
	if not path.exists():
		return []

	with path.open("r", encoding="utf-8") as file:
		data = json.load(file)

	habits: List[Habit] = []
	for item in data:
		habit = Habit(item["name"], item["created_date"])
		for done_date in item.get("completion_dates", []):
			habit.mark_done(done_date)
		habits.append(habit)

	return habits
