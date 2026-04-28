import requests

def request_gold_api(start_date :str, end_date :str):
    url = f'https://api.nbp.pl/api/cenyzlota/{start_date}/{end_date}/?format=json'
    response = requests.get(url, stream=True)
    gold_prices = response.json()
    return gold_prices

if __name__ == '__main__':
    output = request_gold_api(start_date= '2026-01-01', end_date='2026-02-28')
    print(output)
