import qrcode
from PIL import Image

qr = qrcode.QRCode(version=1, box_size=10, border=4, error_correction=qrcode.constants.ERROR_CORRECT_H)

qr.add_data('https://www.facebook.com/share/17PLB7YE9L/?mibextid=wwXIfr')

qr.make(fit=True)

img = qr.make_image(fill_color="#E1306C", back_color="white")    

img.save('Rommans_Facebook.png')
