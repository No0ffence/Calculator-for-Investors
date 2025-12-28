import csv

from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String
from sqlalchemy.sql.sqltypes import Float
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

Base = declarative_base()

class Companies(Base):
    __tablename__ = 'companies'

    ticker = Column(String, primary_key=True)
    name = Column(String)
    sector = Column(String)


class Financial(Base):
    __tablename__ = 'financial'

    ticker = Column(String, primary_key=True)
    ebitda = Column(Float)
    sales = Column(Float)
    net_profit = Column(Float)
    market_price = Column(Float)
    net_debt = Column(Float)
    assets = Column(Float)
    equity = Column(Float)
    cash_equivalents = Column(Float)
    liabilities = Column(Float)


engine = create_engine('sqlite:///investor.db', echo=False)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

def load_csv_to_db():
    if not session.query(Companies).first():
        with open("test/companies.csv") as companies:
            file_reader = csv.DictReader(companies, delimiter=",")
            session.add_all(Companies(**row) for row in file_reader)
        session.commit()

    if not session.query(Financial).first():
        with open("test/financial.csv") as financials:
            file_reader = csv.DictReader(financials, delimiter=",")
            field_types = {
                "ebitda": float,
                "sales": float,
                "net_profit": float,
                "market_price": float,
                "net_debt": float,
                "assets": float,
                "equity": float,
                "cash_equivalents": float,
                "liabilities": float
            }
            financial_data = []
            for row in file_reader:
                for field, f_type in field_types.items():
                    row[field] = f_type(row[field]) if row[field] else None
                financial_data.append(Financial(**row))
        session.add_all(financial_data)
        session.commit()


def create_company():
    print("Enter ticker (in the format 'MOON'):")
    ticker = input()
    print("Enter company (in the format 'Moon Corp'):")
    name = input()
    print("Enter industries (in the format 'Technology'):")
    sector = input()
    print("Enter ebitda (in the format '987654321'):")
    ebitda = float(input())
    print("Enter sales (in the format '987654321'):")
    sales = float(input())
    print("Enter net profit (in the format '987654321'):")
    net_profit = float(input())
    print("Enter market price (in the format '987654321'):")
    market_price = float(input())
    print("Enter net debt (in the format '987654321'):")
    net_debt = float(input())
    print("Enter assets (in the format '987654321'):")
    assets = float(input())
    print("Enter equity (in the format '987654321'):")
    equity = float(input())
    print("Enter cash equivalents (in the format '987654321'):")
    cash_equivalents = float(input())
    print("Enter liabilities (in the format '987654321'):")
    liabilities = float(input())
    session.add(Companies(ticker=ticker, name=name, sector=sector))
    session.add(Financial(ticker=ticker, ebitda=ebitda, sales=sales, net_profit=net_profit, market_price=market_price, net_debt=net_debt, assets=assets, equity=equity, cash_equivalents=cash_equivalents, liabilities=liabilities))
    session.commit()
    print("Company created successfully!")


def read_company():
    print("Enter company name:")
    name = input()
    query = select(Companies).where(Companies.name.ilike(f"%{name}%"))
    companies = session.scalars(query).all()
    if companies:
        for i, c in enumerate(companies):
            print(f"{i} {c.name}")
        print("Enter company number:")
        choice = input()
        company = companies[int(choice)]
        print(f"{company.ticker} {company.name}")
        query = select(Financial).where(Financial.ticker == company.ticker)
        financial = session.scalar(query)
        print(f"P/E = {round(financial.market_price / financial.net_profit, 2) if financial.net_profit else 'None'}")
        print(f"P/S = {round(financial.market_price / financial.sales, 2) if financial.sales else 'None'}")
        print(f"P/B = {round(financial.market_price / financial.assets, 2) if financial.assets else 'None'}")
        print(f"ND/EBITDA = {round(financial.net_debt / financial.ebitda, 2) if financial.ebitda else 'None'}")
        print(f"ROE = {round(financial.net_profit / financial.equity, 2) if financial.equity else 'None'}")
        print(f"ROA = {round(financial.net_profit / financial.assets, 2) if financial.assets else 'None'}")
        print(f"L/A = {round(financial.liabilities / financial.assets, 2) if financial.assets else 'None'}")

    else:
        print("Company not found!")

def update_company():
    print("Enter company name:")
    name = input()
    query = select(Companies).where(Companies.name.ilike(f"%{name}%"))
    companies = session.scalars(query).all()
    if companies:
        for i, c in enumerate(companies):
            print(f"{i} {c.name}")
        print("Enter company number:")
        choice = input()
        company = companies[int(choice)]
        financial_query = select(Financial).where(Financial.ticker == company.ticker)
        financial = session.scalar(financial_query)

        print("Enter ebitda (in the format '987654321'):")
        financial.ebitda = float(input())
        print("Enter sales (in the format '987654321'):")
        financial.sales = float(input())
        print("Enter net profit (in the format '987654321'):")
        financial.net_profit = float(input())
        print("Enter market price (in the format '987654321'):")
        financial.market_price = float(input())
        print("Enter net debt (in the format '987654321'):")
        financial.net_debt = float(input())
        print("Enter assets (in the format '987654321'):")
        financial.assets = float(input())
        print("Enter equity (in the format '987654321'):")
        financial.equity = float(input())
        print("Enter cash equivalents (in the format '987654321'):")
        financial.cash_equivalents = float(input())
        print("Enter liabilities (in the format '987654321'):")
        financial.liabilities = float(input())

        session.commit()
        print("Company updated successfully!")
    else:
        print("Company not found!")


def delete_company():
    print("Enter company name:")
    name = input()
    query = select(Companies).where(Companies.name.ilike(f"%{name}%"))
    companies = session.scalars(query).all()
    if companies:
        for i, c in enumerate(companies):
            print(f"{i} {c.name}")
        print("Enter company number:")
        choice = input()
        company = companies[int(choice)]
        session.delete(company)
        session.commit()
        print("Company deleted successfully!")


def print_all_companies():
    print("COMPANY LIST")
    companies = session.query(Companies).order_by(Companies.ticker).all()
    if not companies:
        print("No companies found.")
        return
    for c in companies:
        print(f"{c.ticker} {c.name} {c.sector}")


def get_top_ten(numerator_field, denominator_field):
    companies = session.query(Companies).order_by(Companies.ticker).all()
    top_ten = dict()
    for c in companies:
        financial_query = select(Financial).where(Financial.ticker == c.ticker)
        financial = session.scalar(financial_query)
        numerator = getattr(financial, numerator_field, None)
        denominator = getattr(financial, denominator_field, None)

        if numerator is not None and denominator:
            top_ten[c.ticker] = numerator / denominator
    top_ten = sorted(top_ten.items(), key=lambda x: x[1], reverse=True)[:10]
    for ticker, v in top_ten:
        print(f"{ticker} {round(v, 2)}")

def top_ten_menu():
    print("""TOP TEN MENU
0 Back
1 List by ND/EBITDA
2 List by ROE
3 List by ROA""")

    print("Enter an option:")
    choice = input()
    menu_actions = {
        "0": main_menu,
        "1": lambda:  (print("TICKER ND/EBITDA"), get_top_ten("net_debt", "ebitda")),
        "2": lambda:  (print("TICKER ROE"),get_top_ten("net_profit", "equity")),
        "3": lambda:  (print("TICKER ROA"),get_top_ten("net_profit", "assets")),
    }
    action = menu_actions.get(choice)
    if action:
        action()
    else:
        print("Invalid option!")



def crud_menu():
    print("""CRUD MENU
0 Back
1 Create a company
2 Read a company
3 Update a company
4 Delete a company
5 List all companies""")

    print("Enter an option:")
    choice = input()
    menu_actions = {
        "0": main_menu,
        "1": create_company,
        "2": read_company,
        "3": update_company,
        "4": delete_company,
        "5": print_all_companies,
    }
    action = menu_actions.get(choice)
    if action:
        action()
    else:
        print("Invalid option!")



def main_menu():

    menu_actions = {
        "0": lambda: (print("Have a nice day!"), exit()),
        "1": crud_menu,
        "2": top_ten_menu
    }
    while True:
        print("""MAIN MENU
0 Exit
1 CRUD operations
2 Show top ten companies by criteria""")

        print("Enter an option:")
        choice = input()

        action = menu_actions.get(choice)
        if action:
            action()
        else:
            print("Invalid option!")

print("Welcome to the Investor Program!")
load_csv_to_db()
main_menu()
