from PIL import Image, ImageDraw

# Создаём белое изображение
width, height = 500, 300
image = Image.new("RGB", (width, height), "white")  # белый фон
draw = ImageDraw.Draw(image)

# Функция Брезенхема
def draw_line_pil(draw, x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    sx = 1 if dx > 0 else -1 if dx < 0 else 0
    sy = 1 if dy > 0 else -1 if dy < 0 else 0
    dx, dy = abs(dx), abs(dy)

    if dx > dy:
        pdx, pdy = sx, 0
        es, el = dy, dx
    else:
        pdx, pdy = 0, sy
        es, el = dx, dy

    x, y = x1, y1
    error = el / 2

    draw.point((x, y), fill="black")
    for _ in range(el):
        error -= es
        if error < 0:
            error += el
            x += sx
            y += sy
        else:
            x += pdx
            y += pdy
        draw.point((x, y), fill="black")

# Рисуем линию
draw_line_pil(draw, 25, 150 , 425 , 150)
draw_line_pil(draw, 0, 175, 400, 175)
draw_line_pil(draw, 0, 175, 25, 150)
draw_line_pil(draw, 400, 175, 425, 150)
draw_line_pil(draw, 175, 150, 275, 50)
draw_line_pil(draw, 225, 150,325 , 50)
draw_line_pil(draw, 275, 50, 325, 50)
draw_line_pil(draw, 375, 150, 425, 100)
draw_line_pil(draw, 425, 150, 475 , 100)
draw_line_pil(draw, 425, 100, 475, 100)
# Показываем результат
image.show()


