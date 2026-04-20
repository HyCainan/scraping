import requests

# ataque ddos seria um ataque de respostas realizando multiplas requisiçoes 

url = 'http://www.google.com'
res = requests.get(url)
print(res.status_code)
print(res.headers)

with open('google.com', 'w') as f:
    f.write(res.text)
    print('done!')