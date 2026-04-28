from app.reports.clickbait import ClickbaitReport

#==================================
#=========регистр отчетов==========
#==================================
'''
Добавить новый отчёт:

REPORTS["new_report"] = NewReport

без изменения main.py.
'''
REPORTS = {
    "clickbait": ClickbaitReport
}