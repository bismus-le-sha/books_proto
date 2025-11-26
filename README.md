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

### Подборка исследований по сравнению REST, RPC/gRPC и GraphQL в микросервисной архитектуре

Я составил подборку из трех ключевых исследований, где проводилось сравнение указанных подходов с акцентом на бенчмарки и измерения производительности (время отклика, пропускная способность, стабильность). Приоритет отдавался академическим работам с количественными данными. Для каждой статьи приведено краткое резюме и наиболее важные результаты.

#### [1. **REST or GraphQL?: A Performance Comparative Study** ](https://dl.acm.org/doi/10.1145/3357141.3357149)

_Авторы: Matheus Seabra, Marcos Felipe Carvalho Nazário, Gustavo Henrique Lima Pinto (2019)_

**Краткое резюме:** Исследование оценивает влияние миграции с REST на GraphQL в реальных приложениях (в контексте API, применимых к микросервисам). Методология включала миграцию тестовых приложений и измерение производительности по метрикам: среднее количество запросов в секунду (RPS) и скорость передачи данных. Тестирование проводилось на различных нагрузках, чтобы выявить преимущества и ограничения GraphQL в сценариях с множественными запросами.

**Ключевые результаты:**

- В 2/3 протестированных приложений миграция на GraphQL повысила производительность: рост RPS и скорости передачи данных (конкретные значения зависят от приложения, но в среднем +20–30% по RPS).
- При нагрузках >3000 запросов GraphQL уступал REST по всем метрикам (деградация на 15–25%), из-за overhead на обработку сложных запросов.
- GraphQL выгоден для сценариев с over-fetching в REST, но не для высоконагруженных систем без оптимизации.

#### [2. **Performance Analysis of API Protocol Models as Communication in Microservices Architecture** ](https://jinav.org/index.php/jinav/article/download/3041/2188)

_Авторы: Не указаны в summary (JINAV, год не уточнен, предположительно 2023–2024)_

**Краткое резюме:** Работа анализирует REST, SOAP, GraphQL и RPC (как gRPC-подобный) в микросервисах через нагрузочное и стресс-тестирование с JMeter. Фокус на скорости отклика и стабильности (ошибки под нагрузкой) для CRUD-операций (Create, Read, Update, Delete, Sorting, Searching). Тестирование имитировало микросервисную среду с последовательными вызовами.

**Ключевые результаты:**

- **Время отклика (среднее, мс):** GraphQL — самый быстрый (153–171 мс для всех операций), SOAP — сбалансированный (156–236 мс), RPC — средний (236–267 мс), REST — самый медленный (214–368 мс).
- **Стабильность (процент ошибок под стрессом):** RPC лидирует (0–0.4%), SOAP и GraphQL — средние (9.6–15%), REST — худший (8.4–16.4%).
- Вывод: GraphQL оптимален для скорости в низконагруженных микросервисах, RPC — для надежности, REST не рекомендуется для высоких нагрузок.

#### [3. **Comparative review of selected Internet communication protocols** ](https://arxiv.org/pdf/2212.07475)

_Авторы: Kamiński et al. (arXiv, 2022)_

**Краткое резюме:** Обзор и бенчмарки протоколов (REST, gRPC как RPC, GraphQL, WebSocket, SOAP) для передачи данных в распределенных системах (включая микросервисы). Тестирование на Python-серверах с MongoDB в native Windows и Docker; метрики — латентность (μs) для CRUD-операций (insert/fetch 1/100 сущностей) и overhead трафика (байты). SOAP исключен из бенчмарков из-за устаревания.

**Ключевые результаты:**

- **Латентность (средняя, μs, для fetch 100 сущностей):** gRPC — лидер (11 611–11 730 μs), REST — второй (19 728–24 301 μs), GraphQL — средний (22 107–23 176 μs). GraphQL медленнее всех для одиночных fetch (6 022–6 271 μs).
- **Overhead трафика (байты на операцию):** WebSocket — минимальный (3 069–3 469), gRPC — максимальный (3 811), но с лучшей скоростью; REST и GraphQL — средние (3 298–3 766).
- Вывод: gRPC идеален для высокопроизводительных микросервисов (до 60% быстрее REST на больших данных), GraphQL подходит для сложных запросов, но уступает в простых сценариях; Docker снижает производительность на 10–20%.

Исследования подчеркивают: gRPC/RPC выигрывает в скорости и масштабе, GraphQL — в гибкости (но с overhead), REST — универсален, но уступает под нагрузкой. Рекомендуется комбинировать подходы в гибридных микросервисах.

### Резюме:

Для микросервисов с высокой нагрузкой и строгими контрактами данных gRPC обеспечивает наилучшую производительность. REST проще для интеграции, GraphQL — для гибких запросов клиентами.
