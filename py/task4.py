from PIL import Image

image_path = "circuit-board-isometric-concept_1284-15916 (1).avif" 
img = Image.open(image_path)

width, height = img.size

img = img.convert("RGB")

pixels = img.load()

for x in range(width // 4): 
    for y in range(height):
        pixels[x, y] = (0, 0, 0)  

output_path = "output.jpg"
img.save(output_path)
