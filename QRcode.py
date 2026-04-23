import qrcode
#To strip yhe whitesapces and to take input from the user
url = input("Enter the URL : ").strip()

#File path whre we want to save the file and et which extension of that file
file_path = "qrcode.png"
qr = qrcode.QRCode()

#add URL to qr object of the QRCode Constrictor
qr.add_data(url)

#Generate Qrcode Image
img = qr.make_image()

#Save mage to file path as qrcode.png
img.save(file_path)

print("QR code was Generated..")