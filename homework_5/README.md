# Домашняя работа 5

Три решения на Python 3.10+ без сторонних библиотек. Каждая задача содержит
реализацию, объяснение корректности, оценку сложности, пошаговую визуализацию
и тесты с граничными случаями.

## Структура

```text
homework_5/
├── __init__.py
├── .gitignore
├── README.md
├── tracer/
│   ├── __init__.py
│   ├── tracer.py
│   ├── test_tracer.py
│   ├── demo.py
│   ├── examples.txt
│   └── README.md
├── permutations/
│   ├── __init__.py
│   ├── permutations.py
│   ├── test_permutations.py
│   ├── demo.py
│   ├── examples.txt
│   └── README.md
└── AVL/
    ├── __init__.py
    ├── avl.py
    ├── test_avl.py
    ├── demo.py
    ├── examples.txt
    └── README.md
```

Скопируйте папку `homework_5` целиком в корень своего репозитория.
Все команды ниже выполняются **из родительской папки `homework_5`**,
то есть после переноса — из корня репозитория. Запуск через `-m`
сохраняет корректные импорты между задачами.

## Запуск

Все тесты:

```bash
python -m unittest discover -s homework_5 -t . -v
```

Демонстрации:

```bash
python -m homework_5.tracer.demo
python -m homework_5.permutations.demo
python -m homework_5.AVL.demo
```

В Windows вместо `python` можно использовать `py -3.12`.
Если терминал неверно отображает кириллицу, добавьте флаг `-X utf8`:
`python -X utf8 -m homework_5.AVL.demo`.

## Решения

| Задача | Реализация | Объяснение, сложность и визуализация | Тесты |
|---|---|---|---|
| Tracer | [tracer.py](tracer/tracer.py) | [README](tracer/README.md), [вывод demo](tracer/examples.txt) | [12 тестов](tracer/test_tracer.py) |
| Permutations | [permutations.py](permutations/permutations.py) | [README](permutations/README.md), [вывод demo](permutations/examples.txt) | [15 тестов](permutations/test_permutations.py) |
| AVL | [avl.py](AVL/avl.py) | [README](AVL/README.md), [вывод demo](AVL/examples.txt) | [21 тест](AVL/test_avl.py) |

Проверено на Python 3.12: **48 тестов, OK**. Параметризованные проверки
дополнительно перебирают 364 небольших массива и выполняют 3000 случайных
операций над AVL с фиксированными seed.

`examples.txt` в каждой папке — сохранённый вывод соответствующего `demo.py`.
Текстовые деревья и трассы можно читать непосредственно в репозитории.

## Принятые соглашения

- Tracer работает с обычными синхронными функциями. Отступ — два пробела
  на уровень; `->` обозначает вход, `<-` — возврат, `!!` — исключение.
- Перестановки строятся для массива целых чисел. Если во входе есть повторы,
  одинаковые итоговые массивы возвращаются один раз. Для пустого массива
  результат — `[[]]`. Визуализация включена по умолчанию.
- AVL хранит уникальные целые ключи. Повторная вставка и удаление
  отсутствующего ключа возвращают `False`, не меняя содержимое дерева.
  Поиск возвращает `bool`.
