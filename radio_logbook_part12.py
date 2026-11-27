# === Stage 12: Избранное ===
# Project: RadioLogbook
import datetime


class Favorite:
    def __init__(self, contact_id):
        self.contact_id = contact_id
        self.is_favorite = False

    def toggle(self):
        self.is_favorite = not self.is_favorite
        return self.is_favorite

    def set_favorite(self, value):
        self.is_favorite = bool(value)


class RadioLogbookFavorites:
    def __init__(self):
        self._favorites = {}

    def add_favorite(self, contact_id):
        favorite = self._favorites.get(contact_id)
        if favorite is None:
            favorite = Favorite(contact_id)
            self._favorites[contact_id] = favorite
        favorite.set_favorite(True)
        return favorite

    def remove_favorite(self, contact_id):
        favorite = self._favorites.get(contact_id)
        if favorite is not None:
            favorite.set_favorite(False)
        return favorite

    def is_favorite(self, contact_id):
        favorite = self._favorites.get(contact_id)
        return favorite.is_favorite if favorite else False

    def get_favorite(self, contact_id):
        return self._favorites.get(contact_id)

    def list_favorites(self):
        return list(self._favorites.values())

    def list_favorite_ids(self):
        return [contact_id for contact_id, favorite in self._favorites.items() if favorite.is_favorite]

    def clear(self):
        self._favorites.clear()

    def count_favorites(self):
        return sum(1 for favorite in self._favorites.values() if favorite.is_favorite)


if __name__ == "__main__":
    favorites = RadioLogbookFavorites()
    favorites.add_favorite("UA0ABC")
    favorites.add_favorite("RU1QD")
    favorites.add_favorite("DL1FAG")
    print("Избранных:", favorites.list_favorite_ids())
    favorites.remove_favorite("UA0ABC")
    print("Избранных:", favorites.list_favorite_ids())
    print("Кол-во:", favorites.count_favorites())
