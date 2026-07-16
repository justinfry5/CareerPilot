import pandas as pd

EXCEL_FILE = "data/companies.xlsx"


def load_companies():
    """
    Reads the company spreadsheet and returns
    a list of dictionaries containing company
    information.
    """

    df = pd.read_excel(EXCEL_FILE)

    companies = []

    for _, row in df.iterrows():

        company = row["Company name"]

        careers_url = row.iloc[4]  # Column E

        if pd.notna(company) and pd.notna(careers_url):

            companies.append({
                "company": company,
                "careers_url": careers_url
            })

    return companies