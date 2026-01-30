# -*- coding: utf-8 -*-
import qrcode
from PIL import Image
import base64
import io
import sys

# إصلاح مشكلة الترميز في Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

print("Creating ultra-compressed signature QR code...")

# قراءة صورة التوقيع
with open('signature.png', 'rb') as image_file:
    image_data = image_file.read()

img = Image.open(io.BytesIO(image_data))

# ضغط شديد جداً
max_size = (120, 120)
img.thumbnail(max_size, Image.Resampling.LANCZOS)

# تحويل إلى RGB
if img.mode != 'RGB':
    if img.mode == 'RGBA':
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])
        img = background
    else:
        img = img.convert('RGB')

# ضغط بجودة منخفضة جداً
output = io.BytesIO()
img.save(output, format='JPEG', quality=30, optimize=True)
compressed_data = output.getvalue()

image_base64 = base64.b64encode(compressed_data).decode('utf-8')

print(f"Compressed image: {len(compressed_data)} bytes")
print(f"Base64 length: {len(image_base64)} characters")

# محاولة QR مباشر للصورة فقط
simple_data = f"data:image/jpeg;base64,{image_base64}"

print(f"Data URL length: {len(simple_data)} characters")

qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=4,
    border=1,
)

try:
    qr.add_data(simple_data)
    qr.make(fit=True)
    
    img_qr = qr.make_image(fill_color="black", back_color="white")
    img_qr.save('signature_qr.png')
    
    # حفظ الصورة المضغوطة أيضاً
    with open('signature_compressed.jpg', 'wb') as f:
        f.write(compressed_data)
    
    print('\nSUCCESS! QR code created!')
    print('Scan with your phone to view the signature!')
    print('No hosting needed - image is embedded in QR!')
    
except ValueError as e:
    print(f'\nERROR: {e}')
    print('The signature image is too complex for QR code.')
    print('QR codes can hold max ~2953 characters.')
    print(f'Your data needs {len(simple_data)} characters.')