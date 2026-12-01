import PIL.Image as Image

png_to_cut = "/home/luke/Projects/SREM15/assets/terrain.png"

image = Image.open(png_to_cut)
w, h = image.size

parts_horizontal = 10
parts_vertical = 10
part_width = w // parts_horizontal
part_height = h // parts_vertical

images_parts = {}

for x in range(0, w):
    part_x = int((x // part_width) % parts_horizontal)
    for y in range(0, h):
        part_y = y // part_height

        pair = (part_x, part_y)
        if pair in images_parts:
            part_image = images_parts[pair]
        else: 
            part_image = Image.new("RGBA", (part_width, part_height))
            images_parts[pair] = part_image

        part_image.putpixel((x - part_x * part_width, y - part_y * part_height), image.getpixel((x,y)))


images_parts[(2,2)].show()