def calculate_average(numbers):
    total = 0

    for number in numbers:
        total += number

    return total / len(numbers)


def get_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user

    return users[0]