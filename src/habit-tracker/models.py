from datetime import date, datetime, timedelta
from typing import List, Optional, Union


DateLike = Union[date, datetime, str]


class Habit:
	def __init__(self, name: str, created_date: Optional[DateLike] = None) -> None:
		self.name = name
		self.created_date = self._to_date(created_date) if created_date else date.today()
		self.completion_dates: List[date] = []

	def _to_date(self, value: DateLike) -> date:
		if isinstance(value, datetime):
			return value.date()
		if isinstance(value, date):
			return value
		if isinstance(value, str):
			return datetime.strptime(value, "%Y-%m-%d").date()
		raise TypeError("Date must be a date, datetime, or YYYY-MM-DD string")

	def mark_done(self, done_date: Optional[DateLike] = None) -> None:
		target_date = self._to_date(done_date) if done_date else date.today()

		if target_date not in self.completion_dates:
			self.completion_dates.append(target_date)
			self.completion_dates.sort()

	def get_streak(self) -> int:
		if not self.completion_dates:
			return 0

		completed = set(self.completion_dates)
		current = max(completed)
		streak = 0

		while current in completed:
			streak += 1
			current -= timedelta(days=1)

		return streak

	def get_total_completions(self) -> int:
		return len(self.completion_dates)