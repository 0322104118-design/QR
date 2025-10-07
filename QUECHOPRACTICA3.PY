from rembg import remove
from PIL import Image
entraint = 'aleman.jfif'
salidout = 'Perro aleman.png'
inp = Image.open(entraint)
output = remove(inp)
output.save(salidout)
Image.open(salidout)