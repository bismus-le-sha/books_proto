# BookService gRPC

gRPC-сервис для управления коллекцией книг. Реализованы операции получения всех книг, работы с одной книгой, добавления, обновления и удаления.

---

## Содержание

- [Описание проекта](#описание-проекта)
- [Установка](#установка)
- [Генерация protobuf](#генерация-protobuf)
- [Запуск сервера](#запуск-сервера)
- [Запуск клиента](#запуск-клиента)
- [Примеры работы](#примеры-работы)
- [Исследовательская часть](#исследовательская-часть)

---

## Описание проекта

Сервис реализован на Python с использованием `grpcio` и `protobuf`.

Функциональность:

- Получение всех книг (`GetAllBooks`)
- Получение книги по ID (`GetBook`)
- Добавление новой книги (`CreateBook`)
- Обновление существующей книги (`UpdateBook`)
- Удаление книги (`DeleteBook`)

Протокол описан в `proto/books.proto`.

---

## Структура проекта

```
src/
├── services/
│   ├── server.py
│   └── client.py
├── generated/
│   ├── books_pb2.py
│   └── books_pb2_grpc.py
proto/
└── books.proto
proto_generate.py
requirements.txt
README.md
```

---

## Установка

1. Создать виртуальное окружение:

```bash
python -m venv env
source env/bin/activate      # Linux / macOS
env\Scripts\activate         # Windows
```

2. Установить зависимости:

```
pip install -r requirements.txt
```

requirements.txt:

```
grpcio==1.62.2
grpcio-tools==1.62.2
protobuf==4.25.3
```

## Генерация protobuf

Сгенерировать Python-код из .proto:

```
python proto_generate.py
```

Файлы будут созданы в src/generated.

## Запуск сервера

```
python -m src.services.server
```

Сервер запускается на localhost:50051.

## Запуск клиента

```
python -m src.services.client
```

Клиент демонстрирует:

- Получение всех книг
- Получение книги по ID
- Создание новой книги
- Обновление книги
- Удаление книги

## Примеры работы

```
--- All books ---
2: Brave New World (Aldous Huxley, 1932)
Description: Антиутопия о будущем технологически развитого общества
Link: https://en.wikipedia.org/wiki/Brave_New_World

1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four

1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four

1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four

1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four

--- Get book with id=1 ---
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four

1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four

--- Get book with id=1 ---
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
1: 1984 (George Orwell, 1949)
Description: Дистопия о тоталитарном государстве
Description: Дистопия о тоталитарном государстве
Link: https://en.wikipedia.org/wiki/Nineteen_Eighty-Four

--- Get book with id=1 ---
1984 by George Orwell
--- Create new book ---
Created: Fahrenheit 451
--- Update book id=5 ---
Updated description: Роман-антиутопия о цензуре и сожжении книг
--- Delete book id=5 ---
Deleted: Fahrenheit 451
```

## Исследовательская часть

В рамках практики проведено сравнение архитектур микросервисов: REST vs gRPC (RPC) vs GraphQL.

Выводы:

- REST прост для реализации, имеет широкую поддержку, но при больших нагрузках и сложных типах данных может работать медленнее.

- gRPC (RPC) обеспечивает бинарную передачу, строгую типизацию и лучшую производительность на больших данных. Хорошо подходит для микросервисов.

- GraphQL позволяет гибко запрашивать только нужные поля, снижая передачу лишних данных. Производительность зависит от реализации сервера.

### Резюме:

Для микросервисов с высокой нагрузкой и строгими контрактами данных gRPC обеспечивает наилучшую производительность. REST проще для интеграции, GraphQL — для гибких запросов клиентами.
