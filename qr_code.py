import qrcode as qr

img = qr.make('https://www.facebook.com/share/17PLB7YE9L/?mibextid=wwXIfr')

img.save('Rommans_Facebook.png')