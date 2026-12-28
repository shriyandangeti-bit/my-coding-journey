
def wifi_tools():
    while True:
        print("\n===== WI-FI TOOLS =====")
        print("1. Wi-Fi Information")
        print("2. Network Safety Tips")
        print("3. Back")

        choice = input("\nChoose: ")

        if choice == "1":
            print("\nCYBERX Wi-Fi Scanner")
            print("Status: Demo mode")
            print("No networks scanned yet.")
        elif choice == "2":
            print("\nNETWORK SAFETY")
            print("- Use strong passwords.")
            print("- Update your router.")
            print("- Avoid unknown networks.")
        elif choice == "3":
            break
        else:
            print("Invalid choice!")


def nfc_tools():
    while True:
        print("\n===== NFC TOOLS =====")
        print("1. What is NFC?")
        print("2. NFC Safety")
        print("3. Tag Scanner Demo")
        print("4. Back")

        choice = input("\nChoose: ")

        if choice == "1":
            print("\nNFC means Near Field Communication.")
            print("It allows nearby devices to exchange data.")
        elif choice == "2":
            print("\nNFC SAFETY")
            print("- Only scan tags you trust.")
            print("- Never share private card information.")
            print("- Check links before opening them.")
        elif choice == "3":
            print("\nCYBERX NFC SCANNER")
            print("Demo mode: No physical tag connected.")
        elif choice == "4":
            break
        else:
            print("Invalid choice!")


def ir_remote():
    while True:
        print("\n===== CYBERX IR REMOTE =====")
        print("1. Power Button")
        print("2. Volume Up")
        print("3. Volume Down")
        print("4. Mute")
        print("5. Back")

        choice = input("\nChoose: ")

        if choice == "1":
            print("Demo: Power button selected!")
        elif choice == "2":
            print("Demo: Volume increased!")
        elif choice == "3":
            print("Demo: Volume decreased!")
        elif choice == "4":
            print("Demo: Mute selected!")
        elif choice == "5":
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
            nfc_tools()
        elif choice == "3":
            ir_remote()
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

