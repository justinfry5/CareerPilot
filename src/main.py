from excel_manager import get_company_list

companies = get_company_list()

print("\nInternship Monitor\n")

print(f"Companies Found: {len(companies)}\n")

for company in companies:
    print(company)