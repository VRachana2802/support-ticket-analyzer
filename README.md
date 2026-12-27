# Support Ticket Analyzer

Analyses support tickets from four manufacturing sites using SQL, and produces an Excel report
showing SLA breaches, top causes, monthly trend and recurring issues per site.

**The data is synthetic.** It is randomly generated, so the results say nothing about any real company.

## Run
    pip install -r requirements.txt
    python report.py      # creates tickets.db and report.xlsx
    python -m pytest

## SQL used
JOIN, GROUP BY, HAVING, CTEs and window functions (SUM OVER, LAG, RANK).

## Limitations
- Resolution time is elapsed hours; business hours and holidays are ignored.
- Every ticket is treated as resolved.
