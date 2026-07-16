from turtle import*
pen_shape= ['arrow', 'classic', 'turtle', 'circle', 'square']
colors= ['darkred', 'darkorange', 'lime', 'cyan']
bgcolor('black')
speed(300)
for i in range(360):
    pendown()
    shape(pen_shape[i % 5])
    pencolor( colors[i % 4])
    goto(10, 20)
    forward(200)
    right(91)
    back(100)
    left(90)
    dot()
    forward(100)
    stamp()
    penup()
done()