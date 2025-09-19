from PIL import Image, ImageDraw

def draw_circle_bresenham(image_draw, xc, yc, r):
    """
    Рисует окружность с центром (xc, yc) и радиусом r
    с помощью алгоритма Брезенхема.
    image_draw — объект ImageDraw.Draw
    """
    x = 0
    y = r
    d = 3 - 2 * r  # начальное значение ошибки

    def plot_8_points(x, y):
        """Рисуем 8 симметричных точек"""
        image_draw.point((xc + x, yc + y), fill='black')
        image_draw.point((xc - x, yc + y), fill='black')
        image_draw.point((xc + x, yc - y), fill='black')
        image_draw.point((xc - x, yc - y), fill='black')
        image_draw.point((xc + y, yc + x), fill='black')
        image_draw.point((xc - y, yc + x), fill='black')
        image_draw.point((xc + y, yc - x), fill='black')
        image_draw.point((xc - y, yc - x), fill='black')

    # Начинаем с точки (0, r)
    plot_8_points(x, y)

    while x < y:
        x += 1
        if d < 0:
            d = d + 4 * x + 6  # остаёмся "высоко"
        else:
            y -= 1
            d = d + 4 * (x - y) + 10  # спускаемся диагонально
        plot_8_points(x, y)


# === Основной код ===
if __name__ == "__main__":
    # Размеры изображения
    width, height = 500, 500 
    background_color = "white"
    line_color = "black"

    # Создаём белое изображение
    image = Image.new("RGB", (width, height), background_color)
    draw = ImageDraw.Draw(image)

    # Рисуем окружность
    draw_circle_bresenham(draw, 250, 400, 100)
    draw_circle_bresenham(draw, 250, 225, 75)
    draw_circle_bresenham(draw, 250, 100, 50)
    draw_circle_bresenham(draw, 150, 225, 25)
    draw_circle_bresenham(draw, 350, 225, 25)


    # Показываем результат
    image.show()