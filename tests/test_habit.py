import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src" / "habit-tracker"
sys.path.insert(0, str(SRC_DIR))

from models import Habit


class TestHabit(unittest.TestCase):
	def test_streak_calculation(self) -> None:
		habit = Habit("Read")
		habit.mark_done("2026-07-08")
		habit.mark_done("2026-07-09")
		habit.mark_done("2026-07-10")

		self.assertEqual(habit.get_streak(), 3)

	def test_mark_done_twice_same_day(self) -> None:
		habit = Habit("Workout")
		habit.mark_done("2026-07-11")
		habit.mark_done("2026-07-11")

		self.assertEqual(habit.get_total_completions(), 1)

	def test_empty_habit(self) -> None:
		habit = Habit("Meditate")

		self.assertEqual(habit.get_streak(), 0)
		self.assertEqual(habit.get_total_completions(), 0)


if __name__ == "__main__":
	unittest.main()
