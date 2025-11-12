import random

# make big circle outline
outline = Circle(160)
outline.set_position(get_width() / 2, (get_height() / 3) + 100)
outline.set_color(Color.black)
add(outline)

# make big circle inside
circ = Circle(150)
circ.set_position(get_width() / 2, (get_height() / 3) + 100)
circ.set_color(Color.cyan)
add(circ)

# corners of circles:
# 112, 155 - top left corner
# 287 155 - top right corner
# 112 365 - bottom left corner
# 287 365 - bottom right corner

# x values - 112 - 287
# y values - 155 - 365

for i in range(50):
    x = random.randint(112, 287)
    y = random.randint(155, 365)

    lil_circle = Circle(10)
    lil_circle.set_position(x, y)
    lil_circle.set_color(Color.blue)

    lil_outline = Circle(20)
    lil_outline.set_position(x, y)
    lil_outline.set_color(Color.purple)

    add(lil_outline)
    add(lil_circle)