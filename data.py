import random


class Url:
    STELLAR_BURGERS_URL = 'https://stellarburgers.education-services.ru'
    ENDPOINT_CREATING_USER = '/api/auth/register'
    ENDPOINT_LOGIN = '/api/auth/login'
    ENDPOINT_USER = '/api/auth/user'
    ENDPOINT_ORDER = '/api/orders'


class ResponseMessage:
    USER_ALREADY_EXISTS = {"success": False,
                           "message": "User already exists"}
    NOT_ENOUGH_DATA_FOR_CREATE = {"success": False,
                                  "message": "Email, password and name are required fields"}
    EMAIL_OR_PASSWORD_ARE_INCORRECT = {"success": False,
                                       "message": "email or password are incorrect"}
    YOU_SHOULD_BE_AUTHORISED = {"success": False,
                                "message": "You should be authorised"}
    INGREDIENTS_MUST_BE_PROVIDED = {"success": False,
                                    "message": "Ingredient ids must be provided"}
    INTERNAL_SERVER_ERROR = 'Internal Server Error'


class Ingredients:
    BUNS = ['6ae327a87e8698001b542b39']
    INGREDIENTS = ['6ae327a87e8698001b542b40',
                   '6ae327a87e8698001b542b41',
                   '6ae327a87e8698001b542b42',
                   '6ae327a87e8698001b542b43',
                   '6ae327a87e8698001b542b44',
                   '6ae327a87e8698001b542b45',
                   '6ae327a87e8698001b542b46',
                   '6ae327a87e8698001b542b3d',
                   '6ae327a87e8698001b542b3a',
                   '6ae327a87e8698001b542b3b',
                   '6ae327a87e8698001b542b3c',
                   '6ae327a87e8698001b542b3e']
    BUN = random.choice(BUNS)
    INGREDIENT = random.choice(INGREDIENTS)