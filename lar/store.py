from lar.singleton import Singleton
from pathlib import Path
from pickle import dump, load

class Store(metaclass=Singleton):
    """
    A non-volatile store for storing and retrieving objects.
    """

    STORE_PATH = Path(__file__).parent / 'store.pkl.local'

    def __init__(self):
        self._store = {}
        self.load()

    def __contains__(self, name):
        """
        Check if a value is registered by its name.
        """
        return name in self._store

    def __delitem__(self, name):
        """
        Delete a value by its name.
        """
        if name in self._store:
            del self._store[name]

    def __setitem__(self, name, value):
        """
        Set a value by its name.
        """
        self._store[name] = value
        self.save()

    def __getitem__(self, name):
        """
        Retrieve a value by its name.
        """
        return self._store[name]

    def get(self, name, default=None):
        """
        Retrieve a value by its name, returning a default if not found.
        """
        return self._store.get(name, default)

    def clear(self):
        """
        Clear the store.
        """
        self._store.clear()
    
    def save(self):
        """
        Save the store to a file.
        """
        with open(self.STORE_PATH, 'wb') as f:
            dump(self._store, f)

    def load(self):
        """
        Load the store from a file.
        """
        if not self.STORE_PATH.exists():
            self._store = {}
            return

        with open(self.STORE_PATH, 'rb') as f:
            self._store = load(f)