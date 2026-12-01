import sys

try:
    import qrcode
    from qrcode.exceptions import DataOverflowError
except ImportError as error:
    message = f"Error: Could not import the 'qrcode' library: {error}"
    if __name__ == "__main__":
        sys.exit(message)
    raise ImportError(message) from error


def generate_qr_code(
    url: str,
    filename: str = "website_qr.png",
    fill_color: str = "black",
    back_color: str = "white",
) -> str:
    """Generates a QR code for a URL, saves it, and returns the filename."""
    url = url.strip()

    if not url:
        raise ValueError("URL cannot be empty.")

    # Automatically prepend https:// if the user omitted the protocol
    if not url.lower().startswith(("http://", "https://")):
        url = f"https://{url}"

    # Configure the QR code layout and error correction
    qr = qrcode.QRCode(
        version=1,  # Controls size (1 is 21x21, scales automatically with fit=True)
        error_correction=qrcode.constants.ERROR_CORRECT_L,  # ~7% error recovery
        box_size=10,  # Pixel size of each individual square
        border=4,  # Thickness of the white border (minimum standard is 4)
    )

    qr.add_data(url)
    qr.make(fit=True)

    # Render and save the image
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(filename)
    return filename


def main():
    try:
        user_url = input("Enter the website URL: ")
        output_file = generate_qr_code(user_url)
    except KeyboardInterrupt:
        print("\nProgram cancelled by user.")
    except EOFError:
        print("\nError: No input received.")
    except DataOverflowError:
        print("Error: The URL is too long to fit in a QR code.")
    except ValueError as error:
        print("Error: Invalid value:", error)
    except OSError as error:
        print("Error: Could not save the image file:", error)
    except Exception as error:
        print("Error: Could not generate the QR code:", error)
    else:
        print(f"QR code generated and saved as '{output_file}'")


if __name__ == "__main__":
    main()