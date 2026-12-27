QUERIES = {
"SLA by site": """
SELECT t.site AS Site, COUNT(*) AS Tickets,
       SUM(t.resolve_hours > s.hours) AS Breaches,
       ROUND(100.0 * SUM(t.resolve_hours > s.hours) / COUNT(*), 1) AS "Breach %"
FROM tickets t JOIN sla s ON s.priority = t.priority
GROUP BY t.site ORDER BY "Breach %" DESC""",

"Top causes": """
WITH c AS (SELECT cause, COUNT(*) AS n FROM tickets GROUP BY cause)
SELECT cause AS Cause, n AS Tickets,
       ROUND(100.0 * n / SUM(n) OVER (), 1) AS "Share %",
       ROUND(100.0 * SUM(n) OVER (ORDER BY n DESC, cause) / SUM(n) OVER (), 1) AS "Cumulative %"
FROM c ORDER BY n DESC, cause""",

"Monthly trend": """
WITH m AS (SELECT substr(opened, 1, 7) AS month, COUNT(*) AS n FROM tickets GROUP BY month)
SELECT month AS Month, n AS Tickets, n - LAG(n) OVER (ORDER BY month) AS "Change"
FROM m ORDER BY month""",

"Recurring issues": """
SELECT site AS Site, cause AS Cause, COUNT(*) AS Tickets,
       RANK() OVER (PARTITION BY site ORDER BY COUNT(*) DESC) AS "Rank in site"
FROM tickets GROUP BY site, cause HAVING COUNT(*) >= 20
ORDER BY site, "Rank in site" """,
}
