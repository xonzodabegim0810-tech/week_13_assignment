import requests

def get_dog_breed_data():
    url = "https://dog.ceo/api/breeds/list/all"
    try:
        response = requests.get(url)
        if response.status_code != 200:
            raise ValueError(f"API error: {response.status_code}")
        api_data = response.json()
        return api_data
    except ValueError as e:
        print(e)
        return None
    except Exception as e:
        error_msg = str(e).lower()
        if "connection" in error_msg or "network" in error_msg:
            print("No internet connection — check your WiFi!")
        elif "404" in error_msg or "not found" in error_msg:
            print("API error: Breed list not found (404).")
        elif "500" in error_msg:
            print("Server error(500) — try later.")
        else:
            print(f"Other issue: {e}")
    

def process_breed_data(data, breed):
    try:
        if not breed.strip():
            raise ValueError("Enter a valid breed name!")

        name = breed.strip().lower()
        description = data["message"][name]

        if description == []:
            print(f"{name[0].upper() + name[1:]} has no describtion.")
        else:
            description.sort() 
            words = ", ".join(description)
            print(f"{name[0].upper() + name[1:]}'s describtion is {words}")

    except KeyError:
        print(f"Dog breed '{name}' not found.")
    except ValueError as e:
        print(f"Input error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
    
dog_breed = input("Enter a dog breed: ")
data = get_dog_breed_data()

if data is not None:
    process_breed_data(data, dog_breed)
