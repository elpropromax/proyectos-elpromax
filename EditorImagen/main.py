#conectar módulos PIL
from PIL import Image
from PIL import ImageFilter
from PIL import ImageEnhance
#create clase ImageEditor
with Image.open("original.jpg") as foto:
    print("Tamaño: ", foto.size)
    print("Formato: ", foto.format)
    print("Tipo: ", foto.mode)

    Perrigga = foto.convert("L")
    print("Tamaño: ", Perrigga.size)
    print("Formato: ", Perrigga.format)
    print("Tipo: ", Perrigga.mode)
    Perrigga.save("Perrigga.jpg")

    PerroBoroso = foto.filter(ImageFilter.BLUR)
    PerroBoroso.save("perrorroso.jpg")

    Perrotado = foto.filter(ImageFilter.BLUR)

    Perreves = foto.transpose(Image.FLIP_LEFT_RIGHT)
    Perreves.save("perreves.jpg")
    #create class constructor
    Perrofacha = ImageEnhance.Contrast(foto)
    Perrofacha = Perrofacha.enhance(1.5)
    Perrofacha.save("prrodrog.jpg")
    #create el método "abrir y mostrar"

    #create métodos para editar el original

#create el objeto de la clase ImageEditor con los datos de las imágenes originales

#edita la imagen y guarda el resultado