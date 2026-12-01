import sys

try:
    import QRGEN_try_except as QRGEN
except ImportError as error:
    print("Error: Could not import QRGEN_try_except:", error)
    sys.exit(1)


def user_input():
    """Asks the user if they want to generate a QR code and calls QRGEN."""
    user = input("Would you like to make a QR code to a site? Y/N: ").strip().upper()

    if user == "Y":
        website = input("Enter the website URL: ").strip()

        if not website:
            print("Error: URL cannot be empty.")
            return

        try:
            output_file = QRGEN.generate_qr_code(website)
        except ValueError as error:
            print("Error: Invalid data for QR code:", error)
        except OSError as error:
            print("Error: Could not save the image file:", error)
        except Exception as error:
            print("Error: Could not generate the QR code:", error)
        else:
            print("Saved scannable PNG image to", output_file)

    elif user == "N":
        print("Okay, no QR code generated. Goodbye!")

    else:
        print("Invalid choice. Please enter Y or N.")


def main():
    try:
        user_input()
    except KeyboardInterrupt:
        print("\nProgram cancelled by user.")
    except EOFError:
        print("\nError: No input received.")


if __name__ == "__main__":
    main()
    