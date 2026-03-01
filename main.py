import requests
from bs4 import BeautifulSoup

class CurrencyConverter:
    def __init__(self):
        try:
            url = "https://bank.gov.ua/ua/markets/exchangerates"
            res = requests.get(url).text
            soup = BeautifulSoup(res, 'html.parser')
            val = soup.find('td', string=lambda t: "Долар США" in t).find_next('td').find_next('td').text
            self.rate = float(val.replace(',', '.'))
        except:
            self.rate = 43.0

    def convert(self, uah):
        return uah / self.rate

conv = CurrencyConverter()

print(f"Курс: {conv.rate} грн за 1$")
money = float(input("Скільки у вас гривень? "))
print(f"Це буде {conv.convert(money):.2f} доларів")