import tkinter
import tkinter.filedialog
import tkinter.simpledialog
import PIL.Image as Image

def unproject(w, h, position : tuple[int, int], HTW, HTH) -> tuple[int,int,int] :

        pos_x = position[0] 
        pos_y = position[1] 
        
        iso_x = pos_x / (HTW * 2 ) + pos_y / (HTH * 2 )
        iso_y = pos_y / (HTH * 2 ) - pos_x / (HTW * 2 )
        iso_z = 0
        return (int(iso_x), int(iso_y), int(iso_z))
        

        

root = tkinter.Tk()

png_to_cut = "/home/luke/Projects/SREM15/assets/terrain.png"
# png_to_cut = tkinter.filedialog.askopenfilename( defaultextension=".png", filetypes=[("Portable Network Graphics file", ".png")])
x_cuts = 10
# x_cuts = tkinter.simpledialog.askinteger("X axis cuts", "How many cuts on horizontal isometric axis?")
y_cuts = 10
# y_cuts = tkinter.simpledialog.askinteger("Y axis cuts", "How many cuts on vertical isometric axis?")

print(png_to_cut)
image = Image.open(png_to_cut)

w, h = image.size

print(w, h)
import time
time.sleep(0.5)

iso_x = -1
iso_y = -1

pixels = 0

pairs = []
sub_images = {} # Map from pair to sub image

for x in range(0,w):
    for y in range(0,h):
        new_iso_x, new_iso_y, _ = unproject(w, h, (x,y), 256, 128)
        if new_iso_x >= 0 and new_iso_y >= 0:
            skip_x = False
            skip_y = False
            if new_iso_x != iso_x:
                print(f"iso_x {new_iso_x}")
                iso_x = new_iso_x
                skip_x = True

            if new_iso_y != iso_y:
                print(f"iso y {new_iso_y}")
                iso_y = new_iso_y
                skip_y = True


            pair = (iso_x, iso_y)
            sub_image = None
            if not pair in pairs:
                sub_image = Image.new("RGBA", (256,128))
                pairs.append(pair)
                sub_images[pair] = sub_image
            else:
                sub_image = sub_images[pair]

            try:
                sub_image.putpixel((x, y), image.getpixel((x,y)))
            except:
                pass

        pixels += 1

assert(w * h == pixels)
print(f"w * h = p", )
print(f"pairs: {pairs}")

sub_images[(0,0)].show()

# root.mainloop()

