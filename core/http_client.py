import requests
def fetch(url):
    try:
        res=requests.get(url,timeout=10)
        res.raise_for_status()
        print("status code:",res.status_code)
        print("response time:",res.elapsed)
        return res.text
    except requests.exceptions.Timeout:
        print("error: request timed out ")
        return None
    

