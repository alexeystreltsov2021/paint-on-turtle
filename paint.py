import turtle as t
w = t.Screen()
t.shape('turtle')
w.screensize(500,500)

def forward():
    t.forward(10)

def clean1():
    t.clear()
    t.up()
    t.goto(0,0)
    t.down()
    t.fillcolor('#000000')
    t.pencolor('#000000')

def pen():
    t.pensize(1)

def pen2():
    t.pensize(2)

def pen3():
    t.pensize(3)

def pen4():
    t.pensize(4)

def pen5():
    t.pensize(5)

def pen6():
    t.pensize(6)

def pen7():
    t.pensize(7)

def pen8():
    t.pensize(8)

def pen9():
    t.pensize(9)

def chernoiy():
    t.pencolor('#000000')

def red():
    t.fillcolor('red')
    t.pencolor('red')

def raz():
    t.left(180)

def green():
    t.fillcolor('green')
    t.pencolor('green')

def yellow():
    t.fillcolor('yellow')
    t.pencolor('yellow')

def orange():
    t.fillcolor('orange')
    t.pencolor('orange')

def blue():
    t.fillcolor('blue')
    t.pencolor('blue')

def purple():
    t.fillcolor('purple')
    t.pencolor('purple')

def rozov():
    t.fillcolor('violet')
    t.pencolor('violet')

def black():
    t.fillcolor('#000000')
    t.pencolor('#000000')


def zakpacka():
    t.begin_fill()

def left():
    t.left(5)

def end():
    t.end_fill()

def right():
    t.right(5)

def up():
    t.up()

def gotox():
    t.up()
    t.goto(0,0)
    t.down()

def down():
    t.down()

def dot():
    t.pencolor('#ffffff')
    t.dot(20)

def dot2():
    t.dot(10000)

    
w.onkey(forward,'space')
w.onkey(clean1,'a')
w.onkey(pen,'1')
w.onkey(pen2,'2')
w.onkey(pen3,'3')
w.onkey(pen4,'4')
w.onkey(pen5,'5')
w.onkey(pen6,'6')
w.onkey(pen7,'7')
w.onkey(pen8,'8')
w.onkey(pen9,'9')
w.onkey(chernoiy,'c')
w.onkey(gotox,'x')
w.onkey(rozov,'v')
w.onkey(purple,'p')
w.onkey(dot,'h')
w.onkey(dot2,'d')
w.onkey(left,'Left')
w.onkey(up,'Up')
w.onkey(down,'Down')
w.onkey(right,'Right')
w.onkey(zakpacka,'f')
w.onkey(end,'e')
w.onkey(black,'0')
w.onkey(raz,'q')
w.onkey(red,'r')
w.onkey(yellow,'y')
w.onkey(green,'g')
w.onkey(orange,'o')
w.onkey(blue,'b')
w.listen()
w.mainloop()