<div align="center">

# 🎫 Support Ticket Analyzer

**Turn raw support tickets into a clear Excel report using Python and SQL**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-SQL-003B57?logo=sqlite&logoColor=white)
![Excel](https://img.shields.io/badge/Report-Excel-217346)
![Pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)

</div>

![Dashboard preview](dashboard.png)

*Preview of the analysis. All data is **synthetic** and does not describe any real company.*

## ✨ What it answers
| | Question |
|---|---|
| ⏱️ | Which site misses its resolution target most often? |
| 🔍 | Which causes create the most tickets? |
| 📈 | How does ticket volume change each month? |
| 🔁 | Which issues keep recurring at each site? |

## ⚙️ How it works
```mermaid
flowchart LR
    A[generate_data.py<br>600 tickets] --> B[(SQLite)]
    B --> C[queries.py<br>SQL analysis]
    C --> D[report.py]
    D --> E[📊 report.xlsx]
```

## 🚦 SLA targets
| Priority | Resolve within |
|---|---|
| 🔴 P1 | 4 hours |
| 🟠 P2 | 24 hours |
| 🟢 P3 | 72 hours |

## 🧠 SQL used
`JOIN` · `GROUP BY` · `HAVING` · `CTE` · `SUM OVER` · `LAG` · `RANK`

## 🚀 Run it
```bash
pip install -r requirements.txt
python report.py
python -m pytest
```

## ✅ Tests
- Totals match across queries and cumulative share reaches 100%.
- A ticket exactly on the SLA limit is not counted as a breach.

## ⚠️ Limitations
- Resolution time is elapsed hours; business hours and holidays are ignored.
- Every ticket is treated as resolved.
