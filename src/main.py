from excel_manager import load_companies
from browser import open_page


def main():

    print("=" * 50)
    print("CareerPilot")
    print("=" * 50)

    companies = load_companies()

    company = companies[0]

    print(f"\nCompany: {company['company']}")
    print(f"Opening: {company['careers_url']}")

    open_page(company["careers_url"])


if __name__ == "__main__":
    main()