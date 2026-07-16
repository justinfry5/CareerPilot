import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXCEL_PATH = PROJECT_ROOT / "data" / "companies.xlsx"


def load_companies():
    """
    Reads the Excel spreadsheet.
    Returns a pandas DataFrame.
    """

    return pd.read_excel(EXCEL_PATH)


def get_company_list():
    """
    Returns a clean list of company names.
    """

    df = load_companies()

    companies = []

    for company in df.iloc[:, 0]:
        if pd.notna(company):
            companies.append(str(company).strip())

    return companies
