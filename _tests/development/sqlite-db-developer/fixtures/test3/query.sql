SELECT id, user_id, created_at, event_type, payload
FROM events
WHERE user_id = :user_id
  AND created_at >= :start_time
  AND created_at < :end_time
ORDER BY created_at DESC, id DESC
LIMIT 50;
