
from PySide6 import QtWidgets
from .ui_main import MainWindow
from .db import init_db, connect
from .pages.dashboard import Dashboard
from .pages.stock import StockPage
from .pages.customers import CustomersPage
from .pages.sales import SalesPage
from .pages.purchases import PurchasesPage
from .pages.accounts import AccountsPage
from .pages.expenses import ExpensesPage
from .pages.payroll import PayrollPage
from .pages.reports import ReportsPage
from pathlib import Path

def run_app():
    init_db(); con = connect()
    app = QtWidgets.QApplication([])
    win = MainWindow()
    helpers = type('H', (), {'fetch_products': lambda self=None: [], 'fetch_customers': lambda self=None: [], 'next_invoice_number': lambda self, t,p,d: f"{p}-2025-001"})()
    pages = [Dashboard(con), SalesPage(con, helpers), PurchasesPage(con, helpers), StockPage(con), CustomersPage(con), AccountsPage(con, helpers), ExpensesPage(con), PayrollPage(con), ReportsPage(con)]
    win.set_pages(pages)
    win.show()
    app.exec()

