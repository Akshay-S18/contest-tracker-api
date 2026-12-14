import requests

BASE_URL="https://codeforces.com/api"

def get_user_info(handle:str) -> dict:
    response= requests.get(
        f"{BASE_URL}/user.info",
        params={"handles":handle},
        timeout=10,
    )
    response.raise_for_status()
    data=response.json()

    if data["status"]!="OK":
        raise ValueError(data.get("comment","Codeforces API error"))

    return data["result"][0]

if __name__=="__main__":
    print(get_user_info("AkshayS1810"))