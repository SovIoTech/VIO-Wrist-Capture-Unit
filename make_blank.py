from PIL import Image

src = Image.open("signature.png")
blank = Image.new("RGBA", src.size, (0, 0, 0, 0))
blank.save("signature_blank.png", "PNG")
print(f"Blank PNG: {blank.size[0]}x{blank.size[1]}")
