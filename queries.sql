-- 1. Which devices need repair, and who or where are they assigned to?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- 2. How many devices are in each status?
SELECT status, COUNT(*) AS device_count
FROM devices
GROUP BY status
ORDER BY status;

-- 3. What is available as a spare, and where can staff find it?
SELECT device_id, device_type, assigned_to AS location
FROM devices
WHERE status = 'Spare'
ORDER BY device_id;
