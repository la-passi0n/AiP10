from PIL import Image, ImageDraw, ImageFont


def congratulation():
    img = Image.open("открытка.jpg")
    crop_area = (501, 145, 1419, 1055)
    cropped_img = img.crop(crop_area)

    name = input("Введите имя для поздравления: ").strip()

    draw = ImageDraw.Draw(cropped_img)
    width, height = cropped_img.size

    text = f"{name}, поздравляю!"

    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        try:
            font = ImageFont.load_default()
        except:
            font = None

    text_position = (width // 2 - 150, height - 100)

    for dx in [-2, -1, 1, 2]:
        for dy in [-2, -1, 1, 2]:
            if font:
                draw.text((text_position[0] + dx, text_position[1] + dy), text, fill="white", font=font)
            else:
                draw.text((text_position[0] + dx, text_position[1] + dy), text, fill="white")

    if font:
        draw.text(text_position, text, fill="red", font=font)
    else:
        draw.text(text_position, text, fill="red")

    output_file = f"открытка_{name}.png"
    cropped_img.save(output_file, "PNG")

    cropped_img.show()

congratulation()