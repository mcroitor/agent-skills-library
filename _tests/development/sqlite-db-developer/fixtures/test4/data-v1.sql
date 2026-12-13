INSERT INTO orders (
    order_id, customer_name, email, delivery_address, total_cents, created_at
) VALUES
    (1, 'Ava Chen', 'ava@example.test', '1 Oak St', 1200, '2025-01-03T10:00:00Z'),
    (2, ' Ava Chen ', ' AVA@EXAMPLE.TEST ', '9 Pine Rd', 2500, '2025-01-04T11:00:00Z'),
    (3, 'A. Chen', 'ava@example.test', '1 Oak St', 700, '2025-01-05T12:00:00Z'),
    (4, 'Walk-in', NULL, '5 Lake Ave', 900, '2025-01-06T13:00:00Z'),
    (5, 'Walk-in', NULL, '5 Lake Ave', 1100, '2025-01-07T14:00:00Z'),
    (6, 'Ava Chen', 'ava@example.test', '1 Oak St', 400, '2025-01-08T15:00:00Z'),
    (7, 'Guest', '', '3 Birch Ln', 600, '2025-01-09T16:00:00Z'),
    (8, ' Guest ', '   ', '3 Birch Ln', 800, '2025-01-10T17:00:00Z');
