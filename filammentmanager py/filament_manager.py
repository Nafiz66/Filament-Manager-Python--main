import json
import os


# Klasse zur Verwaltung von 3D-Druck-Filamenten
class FilamentManager:
    def __init__(self, filename="filaments.json"):
        """Initialisiert den FilamentManager mit einer JSON-Datei.
        
        Args:
            filename (str): Name der JSON-Datei zur Speicherung der Filamente (Standard: 'filaments.json')
        """
        self.filename = filename
        self.filaments = self.load_filaments()

    def load_filaments(self):
        """Lädt die Filament-Daten aus der JSON-Datei.
        
        Returns:
            list: Liste der Filament-Dictionaries oder leere Liste, wenn Datei nicht existiert
        """
        # Prüfe, ob die Datei existiert
        if os.path.exists(self.filename):
            try:
                # Öffne die Datei und lade JSON-Daten
                with open(self.filename, "r", encoding="utf-8") as file:
                    return json.load(file)
            except (json.JSONDecodeError, FileNotFoundError):
                # Bei Fehler leere Liste zurückgeben
                return []
        return []

    def save_filaments(self):
        """Speichert die aktuellen Filament-Daten in die JSON-Datei."""
        # Schreibe die Filamente als formatierte JSON-Daten in die Datei
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.filaments, file, indent=4, ensure_ascii=False)

    def add_filament(self, name, material, weight, price_per_kg):
        """Fügt ein neues Filament zur Liste hinzu und speichert es.
        
        Args:
            name (str): Name des Filaments
            material (str): Material-Typ (z. B. PLA, PETG, ABS)
            weight (float): Restgewicht in Gramm
            price_per_kg (float): Preis pro Kilogramm in Euro
        """
        # Erstelle ein neues Filament-Dictionary mit den übergebenen Parametern
        filament = {
            "name": name,
            "material": material,
            "weight": weight,
            "price_per_kg": price_per_kg
        }
        # Füge das neue Filament zur Liste hinzu und speichere
        self.filaments.append(filament)
        self.save_filaments()
        print("Filament wurde erfolgreich hinzugefügt und gespeichert.")

    def show_filaments(self):
        """Zeigt alle vorhandenen Filamente mit ihren Details an."""
        # Prüfe, ob Filamente vorhanden sind
        if not self.filaments:
            print("Keine Filamente vorhanden.")
            return

        # Gebe Tabelle mit allen Filament-Daten aus
        print("\n--- Vorhandene Filamente ---")
        for index, filament in enumerate(self.filaments, start=1):
            print(
                f"{index}. Name: {filament['name']} | "
                f"Material: {filament['material']} | "
                f"Restmenge: {filament['weight']} g | "
                f"Preis pro kg: {filament['price_per_kg']:.2f} €"
            )

    def use_filament(self, name, amount):
        """Reduziert das Gewicht eines Filaments um die verbrauchte Menge.
        
        Args:
            name (str): Name des Filaments
            amount (float): Verbrauchte Menge in Gramm
        """
        # Durchsuche alle Filamente nach dem gesuchten Namen
        for filament in self.filaments:
            if filament["name"].lower() == name.lower():
                # Validierung: Verbrauch muss positiv sein
                if amount <= 0:
                    print("Der Verbrauch muss größer als 0 sein.")
                    return

                # Prüfe, ob genug Filament vorhanden ist
                if filament["weight"] >= amount:
                    filament["weight"] -= amount
                    self.save_filaments()
                    print(
                        f"{amount} g wurden von '{filament['name']}' abgezogen. "
                        f"Neue Restmenge: {filament['weight']} g"
                    )
                else:
                    print("Nicht genug Filament vorhanden.")
                return

        # Wenn kein Filament gefunden wurde
        print("Filament nicht gefunden.")

    def calculate_cost(self, name, amount):
        """Berechnet die Kosten für eine bestimmte Menge eines Filaments.
        
        Args:
            name (str): Name des Filaments
            amount (float): Menge in Gramm, für die die Kosten berechnet werden sollen
        """
        # Durchsuche alle Filamente nach dem gesuchten Namen
        for filament in self.filaments:
            if filament["name"].lower() == name.lower():
                # Validierung: Menge muss positiv sein
                if amount <= 0:
                    print("Die Menge muss größer als 0 sein.")
                    return

                # Berechne Kosten: (Menge in kg) * Preis pro kg
                cost = (amount / 1000) * filament["price_per_kg"]
                print(
                    f"Die Kosten für {amount} g von '{filament['name']}' "
                    f"betragen {cost:.2f} €"
                )
                return

        # Wenn kein Filament gefunden wurde
        print("Filament nicht gefunden.")