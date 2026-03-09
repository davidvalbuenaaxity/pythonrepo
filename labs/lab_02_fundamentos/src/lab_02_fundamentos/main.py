import json


def load_users(file_path: str):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data

    except FileNotFoundError:
        print("Error: el archivo no existe")
        return []

    except json.JSONDecodeError:
        print("Error: el JSON está mal formado")
        return []


def filter_adults(users):
    adults = []

    for user in users:
        if user["age"] >= 18:
            adults.append(user)

    return adults


def count_by_country(users):
    result = {}

    for user in users:
        country = user["country"]

        if country not in result:
            result[country] = 1
        else:
            result[country] += 1

    return result


def main():
    file_path = "data/users.json"

    users = load_users(file_path)

    if not users:
        return

    adults = filter_adults(users)

    stats = count_by_country(adults)

    print("Usuarios adultos:")
    print(adults)

    print("\nUsuarios por país:")
    print(stats)


if __name__ == "__main__":
    main()
