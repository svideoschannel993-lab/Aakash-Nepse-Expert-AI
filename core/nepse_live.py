import requests

class NepseLive:
    def fetch_live_price(self, symbol):
        try:
            url = 'https://www.nepalstock.com/api/nots/security/' + symbol
            headers = {'User-Agent':'Mozilla/5.0'}
            res = requests.get(url, headers=headers, timeout=10)

            if res.status_code != 200:
                return {'ltp': None, 'source':'CACHE'}

            data = res.json()

            return {
                'ltp': data.get('lastTradedPrice'),
                'volume': data.get('totalTradedQuantity'),
                'source':'LIVE'
            }
        except:
            return {'ltp': None, 'source':'ERROR'}
