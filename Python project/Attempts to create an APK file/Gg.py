import requests
code="LV627753385CN"
auth = requests.get(
            f'https://api.track24.ru/tracking.json.php?apiKey=af2ba9fbe97492f15cd194c7652e4432&domain=google.com&pretty=true&code={code}')
auth.encoding = 'utf-8'
a = auth.json()
print(a['data']['lastPoint']['operation'])