
def wifi_tools():
    while True:
        print("\n===== CYBERX WI-FI TOOLS =====")
        print("1. Wi-Fi Information")
        print("2. Network Safety Tips")
        print("3. Back to Main Menu")

        choice = input("\nChoose: ")

        if choice == "1":
            print("\nWi-Fi Information")
            print("CYBERX Wi-Fi Scanner")
            print("Status: Demo mode")
            print("No networks scanned yet.")

        elif choice == "2":
            print("\nNETWORK SAFETY")
            print("- Use strong passwords.")
            print("- Keep your router updated.")
            print("- Avoid unknown networks.")

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


def main():
    while True:
        print("\n================================")
        print("             CYBERX")
        print("     PERSONAL CYBER MULTITOOL")
        print("================================")
        print("1. Wi-Fi Tools")
        print("2. NFC Tools")
        print("3. IR Remote")
        print("4. Cybersecurity Tools")
        print("5. Settings")
        print("6. Exit")

        choice = input("\nChoose a tool: ")

        if choice == "1":
            wifi_tools()
        elif choice == "2":
            print("NFC Tools coming soon!")
        elif choice == "3":
            print("IR Remote coming soon!")
        elif choice == "4":
            print("Cybersecurity Tools coming soon!")
        elif choice == "5":
            print("Settings coming soon!")
        elif choice == "6":
            print("Shutting down CYBERX...")
            break
        else:
            print("Invalid choice!")


main()
