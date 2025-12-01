import qrcode
from qrcode.constants import ERROR_CORRECT_L

url_a_codificar = input("Url:")
nombre_archivo = input("Nombre archivo de salida: ")

qr = qrcode.QRCode(
    version=1,
    error_correction=ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

qr.add_data(url_a_codificar)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")

img.save(nombre_archivo)

print(f"Codigo QR generado para: {url_a_codificar}")
print(f"Guardado como: {nombre_archivo}")