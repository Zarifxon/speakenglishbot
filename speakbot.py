# import requests

# from pprint import pprint as print

# language = "en-gb"

# word_id = "python"
# url = "https://od-api.oxforddictionaries.com/api/v2/enteries" + language + "/" + word_id.lower()

# response = requests.get(url, headers={"app_id": app_id, "app_key": app_key})
# print(response.status_code)
# # res = r.json()
# # print(res)




import requests
from pprint import pprint as print

import os

app_id = os.environ["OXFORD_APP_ID"]
app_key = os.environ["OXFORD_APP_KEY"]
language = "en-gb"
word_id = "python"
url = "https://od-api.oxforddictionaries.com:443/api/v2/entries/" + language + "/" + word_id.lower()

response = requests.get(url, headers={"app_id": app_id, "app_key": app_key})
print(response.status_code)
print(response.text)