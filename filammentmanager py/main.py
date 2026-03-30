from filament_manager import FilamentManager


# Hauptfunktion des Filament-Managers - Benutzerinterface
def main():
    """Startet die Hauptschleife des Filament-Managers mit Benutzerinterface."""
    # Initialisiere den FilamentManager
    manager = FilamentManager()

    # Hauptschleife für das Benutzermenü
    while True:
        print("\n=== Filament Manager ===")
        print("1. Filament hinzufügen")
        print("2. Filamente anzeigen")
        print("3. Filamentverbrauch eintragen")
        print("4. Kosten berechnen")
        print("5. Programm beenden")

        # Lese Benutzerauswahl
        choice = input("Bitte wähle eine Option: ")

        # Option 1: Neues Filament hinzufügen
        if choice == "1":
            name = input("Name des Filaments: ").strip()
            material = input("Material (z. B. PLA, PETG, ABS): ").strip()

            try:
                # Konvertiere Eingaben zu Floats und füge Filament hinzu
                weight = float(input("Restgewicht in Gramm: "))
                price_per_kg = float(input("Preis pro kg in Euro: "))
                manager.add_filament(name, material, weight, price_per_kg)
            except ValueError:
                # Fehlerbehandlung bei ungültiger Eingabe
                print("Bitte gib bei Gewicht und Preis nur Zahlen ein.")

        # Option 2: Alle Filamente anzeigen
        elif choice == "2":
            manager.show_filaments()

        # Option 3: Filamentverbrauch eintragen
        elif choice == "3":
            name = input("Name des Filaments: ").strip()

            try:
                # Konvertiere Eingabe zu Float und reduziere Filamentmenge
                amount = float(input("Verbrauch in Gramm: "))
                manager.use_filament(name, amount)
            except ValueError:
                # Fehlerbehandlung bei ungültiger Eingabe
                print("Bitte gib für den Verbrauch nur Zahlen ein.")

        # Option 4: Kosten berechnen
        elif choice == "4":
            name = input("Name des Filaments: ").strip()

            try:
                # Konvertiere Eingabe zu Float und berechne Kosten
                amount = float(input("Menge in Gramm für die Kostenberechnung: "))
                manager.calculate_cost(name, amount)
            except ValueError:
                # Fehlerbehandlung bei ungültiger Eingabe
                print("Bitte gib für die Menge nur Zahlen ein.")

        # Option 5: Programm beenden
        elif choice == "5":
            print("Programm wird beendet.")
            break

        # Fehlerbehandlung bei ungültiger Auswahl
        else:
            print("Ungültige Auswahl. Bitte versuche es erneut.")


if __name__ == "__main__":
    main()