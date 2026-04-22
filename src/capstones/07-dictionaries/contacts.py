class Contacts:
    def __init__(self):
        raise NotImplementedError

    def add(self, name, phone, email):
        raise NotImplementedError

    def get(self, name):
        raise NotImplementedError

    def remove(self, name):
        raise NotImplementedError

    def all_names(self):
        raise NotImplementedError

    def find_by_email(self, email):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError
