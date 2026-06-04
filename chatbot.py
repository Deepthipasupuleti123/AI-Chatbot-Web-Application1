import json

with open('responses.json', 'r') as file:
    responses = json.load(file)

def get_response(user_message):
    user_message = user_message.lower()

    for key in responses:
        if key in user_message:
            return responses[key]

    return responses["default"]