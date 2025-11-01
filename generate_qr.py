# generate_qr.py
"""
QR Code generator for Biox Systems assignment.

Usage:
    python generate_qr.py
Then input the URL when prompted.
"""

import qrcode
import sys

def make_qr(url: str, out_path: str = "qrcode.png") -> None:
    """
    Generate QR code image file from url.
    """
    # Create QR with default settings (error correction, box size, border)
    qr = qrcode.QRCode(
        version=None,  # let library pick optimal version
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(out_path)
    print(f"Saved QR code to {out_path}")

def main():
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter URL to encode into QR: ").strip()
    if not url:
        print("No URL supplied. Exiting.")
        return
    make_qr(url)

if __name__ == "__main__":
    main()


