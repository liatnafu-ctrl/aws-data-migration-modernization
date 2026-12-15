-- Read-only validation
SELECT COUNT(*) FROM public.retail_customers;
SELECT * FROM public.retail_cdc_batch_control ORDER BY started_at DESC;
SELECT event_id, COUNT(*) FROM public.retail_cdc_event_control GROUP BY event_id HAVING COUNT(*) > 1;
SELECT COUNT(*) FROM public.retail_customers WHERE _c0 IN (10013,10014,10015,10016);
