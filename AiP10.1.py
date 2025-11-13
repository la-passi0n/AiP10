from PIL import Image

def crop():
    img = Image.open("открытка.jpg")

    crop_area = (501, 145, 1419, 1055)

    cropped_img = img.crop(crop_area)
    cropped_img.save("новая_открытка.jpg")

crop()