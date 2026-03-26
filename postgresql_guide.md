# 📚 PostgreSQL - Полное руководство с нуля

## 🎯 Что такое PostgreSQL?

PostgreSQL - это **сервер баз данных**, который хранит и управляет данными.

### Структура (иерархия):
```
🖥️ СЕРВЕР PostgreSQL (запущен на порту 7575)
│
├── 📦 БАЗА ДАННЫХ "postgres"
│   ├── 📋 ТАБЛИЦА "users"
│   │   └── Строки с данными
│   ├── 📋 ТАБЛИЦА "products"
│   └── 📋 ТАБЛИЦА "orders"
│
├── 📦 БАЗА ДАННЫХ "myshop"
│   └── 📋 ТАБЛИЦА "customers"
│
└── 📦 БАЗА ДАННЫХ "test"
    └── 📋 ТАБЛИЦА "test_data"
```

**Аналогия:**
- **Сервер** = Здание (PostgreSQL на вашем компьютере)
- **База данных** = Квартира/Коробка (контейнер для таблиц)
- **Таблица** = Шкаф с ящиками (структурированные данные)
- **Строка** = Один ящик с конкретными данными
- **Колонка** = Характеристика (имя, возраст, email)

---

## 🚀 Шаг 1: Подключение к PostgreSQL

### Ваша команда подключения:
```bash
psql -U postgres -h localhost -p 7575 -d postgres
```

**Расшифровка:**
- `-U postgres` - имя пользователя
- `-h localhost` - хост (ваш компьютер)
- `-p 7575` - порт (у вас нестандартный 7575)
- `-d postgres` - база данных для подключения

**После ввода пароля вы увидите:**
```
postgres=#
```
Это значит вы подключены к базе "postgres"!

---

## 📋 Шаг 2: Основные команды psql (с обратным слешем \)

```sql
\l                    -- Список всех баз данных
\c имя_базы           -- Переключиться на другую базу
\dt                   -- Список всех таблиц в текущей базе
\d имя_таблицы        -- Структура конкретной таблицы
\du                   -- Список пользователей
\q                    -- Выйти из psql
\?                    -- Помощь по командам psql
\h                    -- Помощь по SQL командам
```

**⚠️ Важно:** Команды с `\` НЕ требуют точки с запятой!

---

## 💾 Шаг 3: Работа с БАЗАМИ ДАННЫХ

### Посмотреть все базы:
```sql
\l
```

### Создать новую базу:
```sql
CREATE DATABASE myshop;
```

### Переключиться на базу:
```sql
\c myshop
```
Теперь вы в базе "myshop"! Промпт изменится: `myshop=#`

### Удалить базу:
```sql
-- Сначала выйти из неё!
\c postgres
DROP DATABASE myshop;
```

---

## 📊 Шаг 4: Работа с ТАБЛИЦАМИ

### Создать таблицу:
```sql
CREATE TABLE people (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    age INTEGER,
    email VARCHAR(100)
);
```

**Типы данных:**
- `SERIAL` - автоинкремент (1, 2, 3...)
- `VARCHAR(50)` - строка до 50 символов
- `INTEGER` - целое число
- `TEXT` - длинный текст
- `DATE` - дата
- `BOOLEAN` - true/false
- `NUMERIC(10,2)` - число с дробной частью

### Посмотреть все таблицы:
```sql
\dt
```

### Посмотреть структуру таблицы:
```sql
\d people
```

### Удалить таблицу:
```sql
DROP TABLE people;
```

---

## ➕ Шаг 5: ВСТАВКА данных (INSERT)

```sql
-- Одна строка
INSERT INTO people (name, age, email) 
VALUES ('Azim', 25, 'azim@example.com');

-- Несколько строк сразу
INSERT INTO people (name, age, email) VALUES
    ('Ivan', 30, 'ivan@mail.ru'),
    ('Maria', 28, 'maria@mail.ru'),
    ('Sergey', 35, 'sergey@mail.ru');

-- Без указания колонок (все по порядку)
INSERT INTO people VALUES (5, 'Alex', 22, 'alex@mail.ru');
```

---

## 🔍 Шаг 6: ВЫБОРКА данных (SELECT)

```sql
-- Все строки и все колонки
SELECT * FROM people;

-- Только определённые колонки
SELECT name, email FROM people;

-- С условием
SELECT * FROM people WHERE age > 25;

-- Несколько условий
SELECT * FROM people WHERE age > 25 AND name = 'Ivan';

-- Сортировка
SELECT * FROM people ORDER BY age DESC;

-- Ограничение количества
SELECT * FROM people LIMIT 3;

-- Поиск по части текста
SELECT * FROM people WHERE email LIKE '%mail.ru';
```

**Операторы WHERE:**
- `=` - равно
- `>` `<` `>=` `<=` - больше, меньше
- `!=` или `<>` - не равно
- `AND` `OR` - логические операторы
- `LIKE` - поиск по шаблону (`%` = любые символы)
- `IN (1, 2, 3)` - в списке значений

---

## ✏️ Шаг 7: ОБНОВЛЕНИЕ данных (UPDATE)

```sql
-- Обновить одно поле
UPDATE people SET age = 26 WHERE name = 'Azim';

-- Обновить несколько полей
UPDATE people SET age = 31, email = 'newemail@mail.ru' WHERE id = 2;

-- Обновить все строки (осторожно!)
UPDATE people SET age = age + 1;
```

**⚠️ ВАЖНО:** Всегда используйте `WHERE`, иначе изменятся ВСЕ строки!

---

## 🗑️ Шаг 8: УДАЛЕНИЕ данных (DELETE)

```sql
-- Удалить конкретную строку
DELETE FROM people WHERE id = 5;

-- Удалить по условию
DELETE FROM people WHERE age < 25;

-- Удалить все строки (осторожно!)
DELETE FROM people;
```

**⚠️ ВАЖНО:** Без `WHERE` удалятся ВСЕ строки!

---

## 🔗 Шаг 9: СВЯЗИ между таблицами

### Пример: магазин

```sql
-- Таблица клиентов
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);

-- Таблица заказов
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(id),
    product VARCHAR(100),
    price NUMERIC(10,2),
    order_date DATE DEFAULT CURRENT_DATE
);

-- Вставить данные
INSERT INTO customers (name, email) VALUES 
    ('Azim', 'azim@mail.com'),
    ('Ivan', 'ivan@mail.com');

INSERT INTO orders (customer_id, product, price) VALUES
    (1, 'Laptop', 50000),
    (1, 'Mouse', 1000),
    (2, 'Keyboard', 3000);

-- Соединить таблицы (JOIN)
SELECT 
    customers.name,
    orders.product,
    orders.price
FROM orders
JOIN customers ON orders.customer_id = customers.id;
```

**Результат:**
```
  name  | product  | price
--------+----------+--------
  Azim  | Laptop   | 50000
  Azim  | Mouse    | 1000
  Ivan  | Keyboard | 3000
```

---

## 📈 Шаг 10: Агрегатные функции

```sql
-- Подсчёт строк
SELECT COUNT(*) FROM people;

-- Сумма
SELECT SUM(price) FROM orders;

-- Среднее значение
SELECT AVG(age) FROM people;

-- Максимум и минимум
SELECT MAX(age), MIN(age) FROM people;

-- Группировка
SELECT customer_id, COUNT(*) as order_count, SUM(price) as total
FROM orders
GROUP BY customer_id;
```

---

## 🛠️ Полезные примеры

### Создать базу для интернет-магазина:
```sql
-- Создать базу
CREATE DATABASE shop;
\c shop

-- Таблица товаров
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200),
    price NUMERIC(10,2),
    stock INTEGER DEFAULT 0
);

-- Таблица пользователей
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Таблица заказов
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Добавить данные
INSERT INTO products (name, price, stock) VALUES
    ('iPhone 15', 80000, 10),
    ('Samsung Galaxy', 60000, 15),
    ('MacBook Pro', 150000, 5);

INSERT INTO users (username, email) VALUES
    ('azim', 'azim@shop.com'),
    ('ivan', 'ivan@shop.com');

-- Сделать заказ
INSERT INTO orders (user_id, product_id, quantity) VALUES (1, 1, 1);

-- Посмотреть все заказы
SELECT 
    users.username,
    products.name,
    orders.quantity,
    orders.order_date
FROM orders
JOIN users ON orders.user_id = users.id
JOIN products ON orders.product_id = products.id;
```

---

## 🎓 Чек-лист для начинающих

### 1️⃣ Основы:
- [ ] Подключиться к PostgreSQL
- [ ] Создать базу данных
- [ ] Переключаться между базами
- [ ] Создать таблицу
- [ ] Посмотреть список таблиц

### 2️⃣ CRUD операции:
- [ ] INSERT - вставить данные
- [ ] SELECT - выбрать данные
- [ ] UPDATE - обновить данные
- [ ] DELETE - удалить данные

### 3️⃣ Продвинутое:
- [ ] Использовать WHERE условия
- [ ] Сортировать ORDER BY
- [ ] Использовать JOIN для связи таблиц
- [ ] Использовать агрегатные функции
- [ ] Создать связи между таблицами (Foreign Key)

---

## 🚨 Частые ошибки

### 1. Забыли точку с запятой:
```sql
postgres=# SELECT * FROM people
postgres-#                         ← ждёт продолжения!
```
**Решение:** Добавьте `;`

### 2. Таблица создалась не в той базе:
**Решение:** Проверьте куда подключены: смотрите на промпт `postgres=#` или `myshop=#`

### 3. UPDATE/DELETE без WHERE:
```sql
UPDATE people SET age = 25;  -- Изменит ВСЕ строки!
```
**Решение:** Всегда добавляйте `WHERE`

### 4. Синтаксическая ошибка:
```sql
CRATE TABLE people ...  -- Опечатка в CREATE
```
**Решение:** Проверьте написание команды

---

## 🔥 Шпаргалка команд

```sql
-- БАЗЫ ДАННЫХ
CREATE DATABASE mydb;           -- Создать
\c mydb                         -- Подключиться
DROP DATABASE mydb;             -- Удалить
\l                              -- Список баз

-- ТАБЛИЦЫ
CREATE TABLE name (...);        -- Создать
DROP TABLE name;                -- Удалить
\dt                             -- Список таблиц
\d table_name                   -- Структура таблицы

-- ДАННЫЕ
INSERT INTO table VALUES (...); -- Вставить
SELECT * FROM table;            -- Выбрать
UPDATE table SET ... WHERE ...; -- Обновить
DELETE FROM table WHERE ...;    -- Удалить

-- ВЫХОД
\q                              -- Выйти из psql
```

---

## 📚 Дальше изучать:

1. **Индексы** - ускорение поиска
2. **Транзакции** - атомарные операции
3. **Views** - сохранённые запросы
4. **Функции** - свой код на SQL
5. **Триггеры** - автоматические действия
6. **Бэкапы** - сохранение данных

---

## ✅ Ваша конфигурация

```
Версия: PostgreSQL 18.1
Порт: 7575 (нестандартный!)
Пользователь: postgres
Путь к данным: /Library/PostgreSQL/18/data
```

**Команда подключения:**
```bash
psql -U postgres -h localhost -p 7575 -d postgres
```

---

**Успехов в изучении PostgreSQL! 🚀**

Сохраните этот файл и используйте как справочник!
