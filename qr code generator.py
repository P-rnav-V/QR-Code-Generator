import qrcode
import os

url = input("Enter URL: ").strip()

filePath = os.path.join(os.getcwd(), "qrcode.png")

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()

img.save(filePath)

print(f"QR code successfully generated at: {filePath}")
