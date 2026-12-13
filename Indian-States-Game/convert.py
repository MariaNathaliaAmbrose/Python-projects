from PIL import Image
img=Image.open("indiamap.png")
img.save("Indiamap.gif","GIF")
print("Done")