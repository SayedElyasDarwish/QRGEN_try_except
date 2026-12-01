import qrcode


def generate_qr_code(
    url: str,
    filename: str = "website_qr.png",
    fill_color: str = "black",
    back_color: str = "white",
) -> str:
    
    # Automatically prepend https:// if the user omitted the protocol
    if not url.startswith(("http://", "https://")):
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


if __name__ == "__main__":
    user_url = input("Enter the website URL: ").strip()

    if not user_url:
        print("Error: URL cannot be empty.")
    else:
        output_file = generate_qr_code(user_url)
        print(f"QR code generated and saved as '{output_file}'")
