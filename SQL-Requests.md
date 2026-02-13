
ERD-диаграмма Базы данных

![img.png](img.png)


Задание 2

2.1 Получение информации о сумме товаров заказанных под каждого клиента (Наименование клиента, сумма)


SELECT
    c.name AS client_name,
    COALESCE(SUM(oi.amount * p.price), 0) AS total_sum
FROM clients c
LEFT JOIN orders o ON c.id = o.client_id
LEFT JOIN order_items oi ON o.id = oi.order_id
LEFT JOIN products p ON oi.product_id = p.id
GROUP BY c.id, c.name
ORDER BY total_sum DESC;

2.2 Найти количество дочерних элементов первого уровня вложенности для категорий номенклатуры.

Вариант 1
SELECT
    c.id,
    c.name,
    COUNT(child.id) AS direct_children_count
FROM categories c
LEFT JOIN categories child ON child.parent_id = c.id
GROUP BY c.id, c.name
ORDER BY c.id;

Вариант 2
SELECT
    c.id,
    c.name,
    COUNT(child.id) AS direct_children_count
FROM categories c
LEFT JOIN categories child
    ON child.path LIKE c.path || '.%' 
    AND (LENGTH(child.path) - LENGTH(REPLACE(child.path, '.', ''))) = 
        (LENGTH(c.path) - LENGTH(REPLACE(c.path, '.', ''))) + 1 
GROUP BY c.id, c.name
ORDER BY c.id;

2.3
2.3.1 Написать текст запроса для отчета (view) «Топ-5 самых покупаемых товаров за последний месяц» (по количеству штук в заказах). В отчете должны быть: Наименование товара, Категория 1-го уровня, Общее количество проданных штук.

WITH product_sales AS (
    SELECT
        p.id AS product_id,
        p.name AS product_name,
        c_root.id AS category_root_id,
        c_root.name AS category_root_name,
        SUM(oi.amount) AS total_sold
    FROM order_items oi
    JOIN orders o ON oi.order_id = o.id
    JOIN products p ON oi.product_id = p.id
    JOIN categories c ON p.category_id = c.id
    JOIN categories c_root ON
        c_root.id = CAST(split_part(c.path, '.', 1) AS integer)
    WHERE o.created_at >= NOW() - INTERVAL '1 month'
    GROUP BY p.id, p.name, c_root.id, c_root.name
)
SELECT
    product_name,
    category_root_name AS category_name,
    total_sold
FROM product_sales
ORDER BY total_sold DESC
LIMIT 5;

Проблемы
1) Вычисление category_root через split_part(path, '.', 1) для каждой строки → долго при большом объеме данных.

2) 2 JOIN на categories → лишние соединения.

3) Фильтр по orders.created_at без индекса → full scan больших таблиц.

4) Агрегация SUM(oi.amount) по миллионам строк → высокая нагрузка при тысячах заказов в день.

Как улучшить 
1) Добавить колонку category_root_id в products → не вычислять path на лету.

2) Создать индексы: orders.created_at, order_items.product_id, products.category_root_id

3) Использовать view (product_monthly_sales).

4) Партиционировать таблицы orders и order_items по месяцу для масштабирования.

