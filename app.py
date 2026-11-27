import requests

def main():
    try: 
        reponse = requests.get("https://api.chucknorris.io/jokes/random", timeout=10)
        reponse.raise_for_status()
        data = reponse.json()
        print(data["value"])
    except:
        print("Erreur de connexion ")

if __name__ == "__main__":
    main()