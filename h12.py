import requests

url = "https://uselessfacts.jsph.pl/random.json?language=en"

def gtrf():
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        print("response:",fact_data)
        print(f"did you know? {fact_data['text']}")
    else:
        print("failed to get the url")

while True:
    user_input = input("press enter for a fact 'exit' to exit")
    if user_input.lower == "exit":
        break
    gtrf()