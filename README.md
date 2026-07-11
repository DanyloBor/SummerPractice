# Habit Tracker

Консольний застосунок на Python для відстеження особистих звичок. Дозволяє додавати звички, щодня відмічати їх виконання та переглядати статистику — поточний streak (кількість днів поспіль) і загальну кількість виконань.

## Функції

- Додавання нової звички
- Відмітка виконання звички на сьогодні
- Перегляд списку звичок зі streak та кількістю виконань
- Видалення звички
- Автоматичне збереження даних у файл `habits.json`

## Структура проєкту

```
habit-tracker-copilot/
├── src/
│   └── habit-tracker/
│       ├── models.py      # Клас Habit: логіка streak, відмітки виконання
│       ├── storage.py     # Збереження/завантаження звичок у JSON
│       └── main.py        # Консольне меню та точка входу
├── tests/
│   └── test_habit.py      # Юніт-тести для класу Habit
├── README.md
├── IDEA.md
└── requirements.txt
```

## Встановлення

1. Клонуй репозиторій:
```bash
git clone https://github.com/DanyloBor/SummerPractice.git
cd SummerPractice
```

2. Встанови залежності (потрібні лише для тестів):
```bash
pip install -r requirements.txt
```

## Запуск

```bash
python src/habit-tracker/main.py
```

Після запуску відкриється меню:
```
Habit Tracker
1. Add new habit
2. Mark habit as done today
3. View all habits with streaks
4. Delete habit
5. Exit
```

Дані автоматично зберігаються у файл `habits.json` поруч з `main.py` і завантажуються при наступному запуску.

## Приклад використання

```
Habit Tracker
1. Add new habit
2. Mark habit as done today
3. View all habits with streaks
4. Delete habit
5. Exit
Choose an option (1-5): 1
Enter new habit name: Читання
Added habit: Читання

Habit Tracker
...
Choose an option (1-5): 2
1. Читання | Streak: 0 | Total: 0
Choose a habit number to mark as done: 1
Marked Читання as done today.

Choose an option (1-5): 3
1. Читання | Streak: 1 | Total: 1
```

## Тестування

Проєкт покритий юніт-тестами (`unittest`), які перевіряють:
- коректний підрахунок streak за послідовні дні
- ігнорування повторної відмітки в один день
- поведінку для звички без жодного виконання

Запуск тестів:
```bash
python -m pytest tests/
```

або:
```bash
python -m unittest tests/test_habit.py
```

## Роль GitHub Copilot у розробці

GitHub Copilot використовувався на всіх основних етапах розробки:

- **Клас `Habit`** (`models.py`) — Copilot згенерував логіку конвертації дат (`_to_date`), метод `mark_done`, а також алгоритм підрахунку `get_streak`, який перевіряє послідовні дні у зворотному напрямку від найпізнішої відмітки.
- **Модуль зберігання** (`storage.py`) — Copilot запропонував функції серіалізації об'єктів `Habit` у JSON та відновлення їх при завантаженні.
- **Консольне меню** (`main.py`) — Copilot допоміг структурувати обробку користувацького вводу та валідацію (перевірка порожньої назви, коректності номера звички).
- **Юніт-тести** (`test_habit.py`) — Copilot згенерував базові тест-кейси для streak, повторної відмітки та порожньої звички; частину сценаріїв довелось скоригувати вручну під конкретну логіку проєкту.

Використання Copilot дозволило прискорити написання шаблонного коду (робота з датами, JSON, консольний ввід/вивід) і зосередитись на перевірці бізнес-логіки та тестуванні.