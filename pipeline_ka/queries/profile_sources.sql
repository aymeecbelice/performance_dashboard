-- Read-only source profiler. Run each statement separately in the company notebook.
-- It checks grain, coverage, volume and cancellation reason cardinality.

-- 1) Controle Interno: coverage and whether shop_id x date_ref is unique.
SELECT
  MIN(date_ref) AS min_date,
  MAX(date_ref) AS max_date,
  COUNT(*) AS rows_total,
  COUNT(DISTINCT shop_id) AS shops,
  COUNT(DISTINCT CONCAT(CAST(shop_id AS STRING), '|', CAST(date_ref AS STRING))) AS shop_days
FROM planning_food_brazil.ka_controle_interno_final;

-- 2) Recent daily volume. This gives the real payload input by day.
SELECT
  date_ref,
  COUNT(*) AS rows_total,
  COUNT(DISTINCT shop_id) AS shops,
  SUM(CASE WHEN is_open = 1 THEN 1 ELSE 0 END) AS open_rows,
  SUM(CASE WHEN is_didi_sign = 1 THEN 1 ELSE 0 END) AS signed_rows
FROM planning_food_brazil.ka_controle_interno_final
WHERE date_ref >= DATE_SUB(CURRENT_DATE, 30)
GROUP BY date_ref
ORDER BY date_ref DESC;

-- 3) Leads Performance: coverage and grain.
SELECT
  MIN(dt) AS min_dt,
  MAX(dt) AS max_dt,
  COUNT(*) AS rows_total,
  COUNT(DISTINCT shop_id) AS shops,
  COUNT(DISTINCT CONCAT(CAST(shop_id AS STRING), '|', CAST(dt AS STRING))) AS shop_days
FROM planning_food_brazil.ka_leads_performance;

-- 4) Cancellation reasons and their real distribution.
SELECT
  cancel_detail_reason,
  SUM(cancellation_count) AS cancellations,
  COUNT(DISTINCT shop_id) AS shops
FROM planning_food_brazil.ka_controle_interno_motivo_cancelamento
WHERE cancel_date >= DATE_SUB(CURRENT_DATE, 90)
  AND LOWER(REPLACE(duty_responsibility, '_', '-')) IN ('b-duty', 'b duty')
GROUP BY cancel_detail_reason
ORDER BY cancellations DESC;

-- 5) Management split for production sizing.
SELECT
  COALESCE(manager, 'SEM GERENCIA') AS manager,
  COUNT(DISTINCT shop_id) AS shops,
  COUNT(*) AS shop_days
FROM planning_food_brazil.ka_controle_interno_final
WHERE date_ref >= DATE_SUB(CURRENT_DATE, 90)
GROUP BY COALESCE(manager, 'SEM GERENCIA')
ORDER BY shop_days DESC;

