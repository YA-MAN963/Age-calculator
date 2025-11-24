from datetime import date

people = []
current_year = date.today().year
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def get_valid_int_input(prompt: str) -> int:
    is_valid_input = False
    result = ""
    while not is_valid_input:
        value = input(prompt).strip()
        if value == "":
            print("Please enter a valid number.")
            continue
        try:
            result = int(value)
            is_valid_input = True
        except ValueError:
            print("Please enter a valid number.")
    return result



def input_and_validation():
    is_input_wished = True
    while is_input_wished:
        name = input("Enter your name: ").strip()
        if name == "":
            break
        day = get_valid_int_input("Enter your day: ")
        month = get_valid_int_input("Enter your month: ")
        year = get_valid_int_input("Enter your year: ")
        if day > 31 or day <= 0 or month > 12 or month <= 0 or year > current_year or year <= 0:
            print(f"Invalid date: {name}")
            print("Please enter a day or month please")
            continue
        if month <= 7 and month % 2 == 0 and day == 31:
            print(f"Invalid date: {name}")
            print("This month can NOT have 31 days")
            continue
        if month >= 8 and month % 2 != 0 and day == 31:
            print(f"Invalid date: {name}")
            print("This month can NOT have 31 days")
            continue
        if month == 2:
            if is_leap_year(year) and day > 29:
                print(f"Invalid date: {name}")
                print("This year ist a leap year, February can only have 29 Days")
                continue
            elif not is_leap_year(year) and day > 28:
                print(f"Invalid date: {name}")
                print("This is not a leap year. February can only have 28 Days")
                continue
        birthdate = date(year, month, day)
        people.append({"name": name, "birthdate": birthdate})



def age_calculator():
    today = date.today()
    for person in people:
        age = today.year - person['birthdate'].year
        if (today.month, today.day) < (person['birthdate'].month, person['birthdate'].day):
            age -= 1
        person['age'] = age

def reverse_input():
    reversed_people = people[::-1]
    return  reversed_people

def descending_sort_people():
    descending_sorted_people = sorted(people, key=lambda p: p['age'], reverse=True)
    return descending_sorted_people

def sunday_kids():
    sunday_kids_people = [person for person in people if person['birthdate'].weekday() == 6]
    return sunday_kids_people

def output():
    print("Normal calculation:")
    for person in people:
        print(f"{person['name']} with the birthdate {person['birthdate']} is {person['age']} years old. The birthday was {person['birthdate'].strftime('%A')}")
    if len(people) > 1 :
        print("oldest and youngest people:")
        oldest_person = max(people, key=lambda human: human['age'])
        youngest_person = min(people, key=lambda human: human['age'])
        print(f"The oldest person is {oldest_person['name']} with age {oldest_person['age']} years old. Was born on {oldest_person['birthdate']} The birthday was a {oldest_person['birthdate'].strftime('%A')}")
        print(f"The youngest person is {youngest_person['name']} with age {youngest_person['age']} years old. . The birthday was a {youngest_person['birthdate'].strftime('%A')}")
    else:
        print("There is no oldest or youngest person")
    descending_sorted_people = descending_sort_people()
    print(f"These are the available people sorted descending:")
    for person in descending_sorted_people:
        print(f"{person['name']} with age {person['age']} years old and was born on {person['birthdate']} and his birthday was {person['birthdate'].strftime('%A')}")
    reversed_people = reverse_input()
    print(f"These are the available people reversed:")
    for person in reversed_people:
        print(
            f"{person['name']} with age {person['age']} years old and was born on {person['birthdate']} and his birthday was {person['birthdate'].strftime('%A')}")
    sunday_born = sunday_kids()
    print(f"These are the available people sunday kids:")
    for person in sunday_born:
        print(f"{person['name']} with the birthdate {person['birthdate']} and age {person['age']} was born on {person['birthdate'].strftime('%A')}")

if __name__ == "__main__":
    input_and_validation()
    age_calculator()
    output()

