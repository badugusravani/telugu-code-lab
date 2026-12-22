-- TODO: Join students and bus_passes to find active passes expiring in December 2026
SELECT
    s.student_name,
    bp.route_name,
    bp.expiry_date
FROM students AS s
JOIN bus_passes AS bp ON s.student_id = bp.student_id;
