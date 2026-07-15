#prompt for input n of number of bitcoins
# if n is not a float, exit using sys.exit and display error message
# query the cap API for the current price of a bitcoin the link is ....rest.coincap.io/v3/assets/bitcoin?apiKey=362b7e94099c7598b05112a5324753c8d2cabc817fdd253670c22f748cf18316....
#output the current price of n bitcoins in USD yo 4 decimal places

import sys
import requests

def is_float(user_input):
    try:
        float(user_input)
        return True
    except ValueError:
        return False

if len(sys.argv)<2:
    print("Missing command-line argument")
    sys.exit(1)

elif not is_float(sys.argv[1]):
    print("Command line argument is not a number")
    sys.exit(1)

else:
    n=float(sys.argv[1])

try:
    import requests

    url = "https://rest.coincap.io/v3/assets/bitcoin"
    api_key = "362b7e94099c7598b05112a5324753c8d2cabc817fdd253670c22f748cf18316"
    headers = {
        "Authorization": f"Bearer {api_key}"}

    response = requests.get(url, headers=headers)
    data=dict(response.json())
    price=float(data["data"]["priceUsd"])
    totalprice=n*price
    print(f"${totalprice:,.4f}")


except requests.RequestException:
    print("Request failed")



