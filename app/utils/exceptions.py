class LoginException(Exception):
    def __init__(self, username: str,password:str):
        self.username = username
        self.password = password

class SettingsException(Exception):
    def __init__(self, messages:str=''):
        self.messages=messages

class GlobalInputException(Exception):
    def __init__(self, messages: str):
        self.messages=messages
