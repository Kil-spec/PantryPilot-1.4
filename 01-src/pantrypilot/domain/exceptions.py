class PantryPilotError(Exception):
    #Basis Klasse für alle Fehler der Anwendung
    pass

class ItemNotFoundError(PantryPilotError):
    def __init__(self, item_id: int) -> None: 
        self.item_id = item_id
        super().__init__(f"Artikel mit der ID {item_id} wurde nicht gefunden!")

class InvalidQuantityError(PantryPilotError):
    def __init__(self, quantity: int) -> None:        
        self.quantity = quantity
        super().__init__(f"Die Menge muss größer als 0 sein! Erhalten: {quantity}")

class DuplicateItemError(PantryPilotError):
    def __init__(self, name: str) -> None: 
        self.name = name
        super().__init__(f"Artikel {name} existiert bereits!")