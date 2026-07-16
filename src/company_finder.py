"""
company_finder.py

Responsible for finding a company's
official website.
"""

from search_engine import search_company


def find_company(company_name):

    print(f"\n========== {company_name} ==========\n")

    website = search_company(company_name)

    if website:

        print(f"Website: {website}")

    else:

        print("Website not found.")