import QRGEN


def user_input():
    """Asks the user if they want to generate a QR code and calls QRGEN."""
    user = input("Would you like to make a QR code to a site? Y/N: ").strip().upper()

    if user == "Y":
        website = input("Enter the website URL: ").strip()

        if len(website) == 0:
            print("Error: URL cannot be empty.")
        else:
            output_file = QRGEN.generate_qr_code(website)
            print("Saved scannable PNG image to", output_file)

    elif user == "N":
        print("Okay, no QR code generated. Goodbye!")

    else:
        print("Invalid choice. Please enter Y or N.")

    return None


def main():
    user_input()
    return None


main()