SELECT
    s.student_name,
    bp.route_name,
    bp.expiry_date
FROM students AS s
JOIN bus_passes AS bp ON s.student_id = bp.student_id
WHERE bp.status = 'active'
  AND bp.expiry_date BETWEEN '2026-12-01' AND '2026-12-31'
ORDER BY bp.expiry_date ASC, s.student_name ASC;
