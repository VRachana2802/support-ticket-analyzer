"""Run the SQL queries and write an Excel report with charts."""
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill
from generate_data import build
from queries import QUERIES

def make_report(db, path="report.xlsx"):
    wb = Workbook()
    wb.remove(wb.active)
    for name, sql in QUERIES.items():
        cur = db.execute(sql)
        ws = wb.create_sheet(name)
        ws.append([d[0] for d in cur.description])
        for row in cur:
            ws.append(row)
        for row in ws.iter_rows():
            for cell in row:
                cell.font = Font(name="Arial", bold=cell.row == 1)
        for cell in ws[1]:
            cell.fill = PatternFill("solid", fgColor="D9E1F2")
        for col in "ABCD":
            ws.column_dimensions[col].width = 24
        ws.freeze_panes = "A2"
        if name != "Recurring issues":
            chart = LineChart() if name == "Monthly trend" else BarChart()
            value_col = 4 if name == "SLA by site" else 2
            chart.title = name
            chart.add_data(Reference(ws, min_col=value_col, min_row=1, max_row=ws.max_row), titles_from_data=True)
            chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=ws.max_row))
            chart.roundedCorners = False
            chart.title.overlay = False
            chart.legend = None
            chart.x_axis.delete = chart.y_axis.delete = False
            ws.add_chart(chart, "F2")
    wb.create_sheet("About").append(["All data in this report is synthetic (randomly generated)."])
    wb.save(path)

if __name__ == "__main__":
    make_report(build())
    print("Created report.xlsx")
