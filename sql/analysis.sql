-- MySQL 8: original five business questions, revised for consistent order grain.
-- Import the official CSV files into tables named after their filenames.

SELECT CASE WHEN DAYOFWEEK(o.order_purchase_timestamp) IN (1,7)
 THEN 'Weekend' ELSE 'Weekday' END AS day_type,
 COUNT(DISTINCT o.order_id) AS paid_orders, ROUND(SUM(p.payment_value),2) AS payments_brl
FROM olist_orders_dataset o JOIN olist_order_payments_dataset p USING(order_id)
GROUP BY day_type;

WITH reviews AS (
 SELECT order_id, review_score, ROW_NUMBER() OVER(PARTITION BY order_id ORDER BY review_answer_timestamp DESC, review_id DESC) AS rn
 FROM olist_order_reviews_dataset
)
SELECT COUNT(DISTINCT p.order_id) AS five_star_credit_card_orders
FROM olist_order_payments_dataset p JOIN reviews r USING(order_id)
WHERE r.rn=1 AND r.review_score=5 AND p.payment_type='credit_card';

WITH pet_orders AS (
 SELECT DISTINCT i.order_id FROM olist_order_items_dataset i
 JOIN olist_products_dataset p USING(product_id) WHERE p.product_category_name='pet_shop'
)
SELECT AVG(TIMESTAMPDIFF(SECOND,o.order_purchase_timestamp,o.order_delivered_customer_date)/86400.0) AS delivery_days
FROM olist_orders_dataset o JOIN pet_orders USING(order_id)
WHERE o.order_status='delivered' AND o.order_delivered_customer_date>=o.order_purchase_timestamp;

WITH city_orders AS (
 SELECT o.order_id FROM olist_orders_dataset o JOIN olist_customers_dataset c USING(customer_id)
 WHERE LOWER(c.customer_city)='sao paulo'
), order_payments AS (
 SELECT p.order_id,SUM(p.payment_value) AS paid FROM olist_order_payments_dataset p JOIN city_orders USING(order_id) GROUP BY p.order_id
)
SELECT (SELECT AVG(i.price) FROM olist_order_items_dataset i JOIN city_orders USING(order_id)) AS avg_item_price,
 (SELECT AVG(paid) FROM order_payments) AS avg_paid_order;

WITH reviews AS (
 SELECT order_id, review_score, ROW_NUMBER() OVER(PARTITION BY order_id ORDER BY review_answer_timestamp DESC, review_id DESC) AS rn
 FROM olist_order_reviews_dataset
)
SELECT r.review_score, AVG(TIMESTAMPDIFF(SECOND,o.order_purchase_timestamp,o.order_delivered_customer_date)/86400.0) AS delivery_days
FROM olist_orders_dataset o JOIN reviews r USING(order_id)
WHERE r.rn=1 AND o.order_status='delivered' AND o.order_delivered_customer_date>=o.order_purchase_timestamp
GROUP BY r.review_score ORDER BY r.review_score;
