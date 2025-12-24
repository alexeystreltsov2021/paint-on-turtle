import turtle as t

r=t.Turtle()
r.speed(0)

r2=t.Turtle()
r2.speed(0)
r2.up()
r2.hideturtle()

w = t.Screen()
t.shape('turtle')
t.speed(0)
t.up()
t.goto(-1000,300)
t.down()
t.goto(1000,300)
t.up()
t.goto(343-145,300)
t.down()
t.goto(343-145,470)
t.up()
t.goto(390,300)
t.down()
t.goto(390,470)
t.up()
t.goto(0,0)



t.up()
t.goto(-765,320+75)
t.down()
t.goto(-635,320+75)
t.goto(-635,320+60)
t.goto(-765,320+60)
t.goto(-765,320+75)
t.up()
t.goto(-760,320+60)
t.down()
t.write('НАЧАТЬ ЗАЛИВКУ - (n)')

t.up()
t.goto(-765,320+45)
t.down()
t.goto(-615,320+45)
t.goto(-615,320+30)
t.goto(-765,320+30)
t.goto(-765,320+45)
t.up()
t.goto(-760,320+30)
t.down()
t.write('ЗАКОНЧИТЬ ЗАЛИВКУ - (e)')

t.up()
t.goto(-765,320+15)
t.down()
t.goto(-585,320+15)
t.goto(-585,320)
t.goto(-765,320)
t.goto(-765,320+15)
t.up()
t.goto(-760,320)
t.down()
t.write('УВЕЛИЧИТЬ ТОЛЩИНУ ПЕРА - (+)')

t.up()
t.goto(-570,320+75)
t.down()
t.goto(-390,320+75)
t.goto(-390,320+60)
t.goto(-570,320+60)
t.goto(-570,320+75)
t.up()
t.goto(-565,320+60)
t.down()
t.write('УМЕНЬШИТЬ ТОЛЩИНУ ПЕРА - (-)')

t.up()
t.goto(-570,320+45)
t.down()
t.goto(-440,320+45)
t.goto(-440,320+30)
t.goto(-570,320+30)
t.goto(-570,320+45)
t.up()
t.goto(-565,320+30)
t.down()
t.write('НАЧАТЬ СТИРАНИЕ - (a)')

t.up()
t.goto(-570,320+15)
t.down()
t.goto(-450,320+15)
t.goto(-450,320+0)
t.goto(-570,320+0)
t.goto(-570,320+15)
t.up()
t.goto(-565,320+0)
t.down()
t.write('ЗАКРАСИТЬ ФОН - (s)')


t.up()
t.goto(-370,320+75)
t.down()
t.goto(-270,320+75)
t.goto(-270,320+60)
t.goto(-370,320+60)
t.goto(-370,320+75)
t.up()
t.goto(-365,320+60)
t.down()
t.write('ОБНУЛЕНИЕ - (%)')



t.up()
t.goto(-370,320+45)
t.down()
t.goto(-250,320+45)
t.goto(-250,320+30)
t.goto(-370,320+30)
t.goto(-370,320+45)
t.up()
t.goto(-365,320+30)
t.down()
t.write('ПОДНЯТЬ ПЕРО - (UP)')



t.up()
t.goto(-370,320+15)
t.down()
t.goto(-230,320+15)
t.goto(-230,320+0)
t.goto(-370,320+0)
t.goto(-370,320+15)
t.up()
t.goto(-365,320+0)
t.down()
t.write('ПОДНЯТЬ ПЕРО - (DOWN)')



t.up()
t.goto(-220,320+75)
t.down()
t.goto(-120,320+75)
t.goto(-120,320+60)
t.goto(-220,320+60)
t.goto(-220,320+75)
t.up()
t.goto(-215,320+60)
t.down()
t.write('ПРЯМО - (SPACE)')



t.up()
t.goto(-220,320+45)
t.down()
t.goto(-120,320+45)
t.goto(-120,320+30)
t.goto(-220,320+30)
t.goto(-220,320+45)
t.up()
t.goto(-215,320+30)
t.down()
t.write('ВПРАВО - (RIGHT)')


t.up()
t.goto(-220,320+15)
t.down()
t.goto(-135,320+15)
t.goto(-135,320+0)
t.goto(-220,320+0)
t.goto(-220,320+15)
t.up()
t.goto(-215,320+0)
t.down()
t.write('ВЛЕВО - (LEFT)')


t.up()
t.goto(-105,300)
t.down()
t.goto(-105,800)


t.up()
t.goto(-90,310)
t.down()
t.fillcolor('violet')
t.begin_fill()
t.goto(185,310)
t.goto(185,320+70)
t.goto(-90,320+70)
t.goto(-90,310)
t.end_fill()

t.up()
t.goto(730,300+40)
t.down()
t.fillcolor('red')
t.begin_fill()
t.goto(350+380,320+40)
t.goto(370+380,320+40)
t.goto(370+380,300+40)
t.goto(350+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(730,300+70)
t.down()
t.fillcolor('#ff6b6b')
t.begin_fill()
t.goto(350+380,320+70)
t.goto(370+380,320+70)
t.goto(370+380,300+70)
t.goto(350+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(350+380,270+40)
t.down()
t.fillcolor('#800000')
t.begin_fill()
t.goto(350+380,290+40)
t.goto(370+380,290+40)
t.goto(370+380,270+40)
t.goto(350+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()
t.goto(320+380,300+40)
t.down()
t.fillcolor('orange')
t.begin_fill()
t.goto(320+380,320+40)
t.goto(340+380,320+40)
t.goto(340+380,300+40)
t.goto(320+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(320+380,300+70)
t.down()
t.fillcolor('#ff914d')
t.begin_fill()
t.goto(320+380,320+70)
t.goto(340+380,320+70)
t.goto(340+380,300+70)
t.goto(320+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(320+380,270+40)
t.down()
t.fillcolor('#874a00')
t.begin_fill()
t.goto(320+380,290+40)
t.goto(340+380,290+40)
t.goto(340+380,270+40)
t.goto(320+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')


t.up()
t.goto(290+380,300+40)
t.down()
t.fillcolor('yellow')
t.begin_fill()
t.goto(290+380,320+40)
t.goto(310+380,320+40)
t.goto(310+380,300+40)
t.goto(290+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(290+380,300+70)
t.down()
t.fillcolor('#fff291')
t.begin_fill()
t.goto(290+380,320+70)
t.goto(310+380,320+70)
t.goto(310+380,300+70)
t.goto(290+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(290+380,270+40)
t.down()
t.fillcolor('#ab9400')
t.begin_fill()
t.goto(290+380,290+40)
t.goto(310+380,290+40)
t.goto(310+380,270+40)
t.goto(290+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')


t.up()
t.goto(260+380,300+40)
t.down()
t.fillcolor('green')
t.begin_fill()
t.goto(260+380,320+40)
t.goto(280+380,320+40)
t.goto(280+380,300+40)
t.goto(260+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(260+380,300+70)
t.down()
t.fillcolor('#96ff98')
t.begin_fill()
t.goto(260+380,320+70)
t.goto(280+380,320+70)
t.goto(280+380,300+70)
t.goto(260+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(260+380,270+40)
t.down()
t.fillcolor('#1b4a25')
t.begin_fill()
t.goto(260+380,290+40)
t.goto(280+380,290+40)
t.goto(280+380,270+40)
t.goto(260+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')


t.up()
t.goto(230+380,300+40)
t.down()
t.fillcolor('#00ffea')#голубой
t.begin_fill()
t.goto(230+380,320+40)
t.goto(250+380,320+40)
t.goto(250+380,300+40)
t.goto(230+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(230+380,300+70)
t.down()
t.fillcolor('#96e3ff')#голубой бледный
t.begin_fill()
t.goto(230+380,320+70)
t.goto(250+380,320+70)
t.goto(250+380,300+70)
t.goto(230+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(230+380,270+40)
t.down()
t.fillcolor('#007a7a')
t.begin_fill()
t.goto(230+380,290+40)
t.goto(250+380,290+40)
t.goto(250+380,270+40)
t.goto(230+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()
t.goto(200+380,300+40)
t.down()
t.fillcolor('blue')
t.begin_fill()
t.goto(200+380,320+40)
t.goto(220+380,320+40)
t.goto(220+380,300+40)
t.goto(200+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(200+380,300+70)
t.down()
t.fillcolor('#a296ff')
t.begin_fill()
t.goto(200+380,320+70)
t.goto(220+380,320+70)
t.goto(220+380,300+70)
t.goto(200+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')


t.up()#строка 2
t.goto(200+380,270+40)
t.down()
t.fillcolor('#1f2163')
t.begin_fill()
t.goto(200+380,290+40)
t.goto(220+380,290+40)
t.goto(220+380,270+40)
t.goto(200+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()
t.goto(170+380,300+40)
t.down()
t.fillcolor('purple')
t.begin_fill()
t.goto(170+380,320+40)
t.goto(190+380,320+40)
t.goto(190+380,300+40)
t.goto(170+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(170+380,300+70)
t.down()
t.fillcolor('#d085ff')
t.begin_fill()
t.goto(170+380,320+70)
t.goto(190+380,320+70)
t.goto(190+380,300+70)
t.goto(170+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#срока 2
t.goto(170+380,270+40)
t.down()
t.fillcolor('#4a2249')
t.begin_fill()
t.goto(170+380,290+40)
t.goto(190+380,290+40)
t.goto(190+380,270+40)
t.goto(170+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()
t.goto(140+380,300+40)
t.down()
t.fillcolor('violet')
t.begin_fill()
t.goto(140+380,320+40)
t.goto(160+380,320+40)
t.goto(160+380,300+40)
t.goto(140+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(140+380,300+70)
t.down()
t.fillcolor('#f6c4ff')
t.begin_fill()
t.goto(140+380,320+70)
t.goto(160+380,320+70)
t.goto(160+380,300+70)
t.goto(140+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(140+380,270+40)
t.down()
t.fillcolor('#935a94')
t.begin_fill()
t.goto(140+380,290+40)
t.goto(160+380,290+40)
t.goto(160+380,270+40)
t.goto(140+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()
t.goto(110+380,300+40)
t.down()
t.fillcolor('pink')
t.begin_fill()
t.goto(110+380,320+40)
t.goto(130+380,320+40)
t.goto(130+380,300+40)
t.goto(110+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 3
t.goto(110+380,300+70)
t.down()
t.fillcolor('#ffe8e8')
t.begin_fill()
t.goto(110+380,320+70)
t.goto(130+380,320+70)
t.goto(130+380,300+70)
t.goto(110+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(110+380,270+40)
t.down()
t.fillcolor('#a6748d')
t.begin_fill()
t.goto(110+380,290+40)
t.goto(130+380,290+40)
t.goto(130+380,270+40)
t.goto(110+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка x 3
t.goto(20+380,300+70)
t.down()
t.fillcolor('#eddacc')
t.begin_fill()
t.goto(20+380,320+70)
t.goto(55+380,320+70)
t.goto(55+380,300+70)
t.goto(20+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка x 3
t.goto(65+380,300+70)
t.down()
t.fillcolor('#8c5934')
t.begin_fill()
t.goto(65+380,320+70)
t.goto(100+380,320+70)
t.goto(100+380,300+70)
t.goto(65+380,300+70)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()
t.goto(80+380,300+40)
t.down()
t.fillcolor('#ffffff')
t.begin_fill()
t.goto(80+380,320+40)
t.goto(100+380,320+40)
t.goto(100+380,300+40)
t.goto(80+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(80+380,270+40)
t.down()
t.fillcolor('#dedede')
t.begin_fill()
t.goto(80+380,290+40)
t.goto(100+380,290+40)
t.goto(100+380,270+40)
t.goto(80+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()
t.goto(50+380,300+40)
t.down()
t.fillcolor('#bdbdbd')
t.begin_fill()
t.goto(50+380,320+40)
t.goto(70+380,320+40)
t.goto(70+380,300+40)
t.goto(50+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#строка 2
t.goto(50+380,270+40)
t.down()
t.fillcolor('#929292')
t.begin_fill()
t.goto(50+380,290+40)
t.goto(70+380,290+40)
t.goto(70+380,270+40)
t.goto(50+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()
t.goto(20+380,300+40)
t.down()
t.fillcolor('#666666')
t.begin_fill()
t.goto(20+380,320+40)
t.goto(40+380,320+40)
t.goto(40+380,300+40)
t.goto(20+380,300+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#стрка 2
t.goto(20+380,270+40)
t.down()
t.fillcolor('#000000')
t.begin_fill()
t.goto(20+380,290+40)
t.goto(40+380,290+40)
t.goto(40+380,270+40)
t.goto(20+380,270+40)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')





t.up()#1
t.goto(0+343,300+53)
t.down()
t.fillcolor('#d0ff00')
t.begin_fill()
t.goto(0+383,300+53)
t.goto(0+383,300+93)
t.goto(0+343,300+93)
t.goto(0+343,300+53)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#2
t.goto(0+343,300+7)
t.down()
t.fillcolor('#ff0077')
t.begin_fill()
t.goto(0+383,300+7)
t.goto(0+383,300+47)
t.goto(0+343,300+47)
t.goto(0+343,300+7)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#3
t.goto(0+343-46,300+7)
t.down()
t.fillcolor('#ff00dd')
t.begin_fill()
t.goto(0+383-46,300+7)
t.goto(0+383-46,300+47)
t.goto(0+343-46,300+47)
t.goto(0+343-46,300+7)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

+53

t.up()#4
t.goto(0+343-46,300+53)
t.down()
t.fillcolor('#a200ff')
t.begin_fill()
t.goto(0+383-46,300+53)
t.goto(0+383-46,300+93)
t.goto(0+343-46,300+93)
t.goto(0+343-46,300+53)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#5
t.goto(0+343-92,300+7)
t.down()
t.fillcolor('#00ffe5')
t.begin_fill()
t.goto(0+383-92,300+7)
t.goto(0+383-92,300+47)
t.goto(0+343-92,300+47)
t.goto(0+343-92,300+7)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#6
t.goto(0+343-92,300+53)
t.down()
t.fillcolor('#00ff9d')
t.begin_fill()
t.goto(0+383-92,300+53)
t.goto(0+383-92,300+93)
t.goto(0+343-92,300+93)
t.goto(0+343-92,300+53)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#7
t.goto(0+343-138,300+7)
t.down()
t.fillcolor('#ff4400')
t.begin_fill()
t.goto(0+383-138,300+7)
t.goto(0+383-138,300+47)
t.goto(0+343-138,300+47)
t.goto(0+343-138,300+7)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')

t.up()#8
t.goto(0+343-138,300+53)
t.down()
t.fillcolor('#575704')
t.begin_fill()
t.goto(0+383-138,300+53)
t.goto(0+383-138,300+93)
t.goto(0+343-138,300+93)
t.goto(0+343-138,300+53)
t.end_fill()
t.up()
t.goto(0,0)
t.down()
t.pencolor('#000000')
t.fillcolor('#000000')




t.pensize(0.5)
r.pensize(0.5)


def fillcolor():
    if t.xcor()>350+380 and t.xcor()<370+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('red')

    if t.xcor()>350+380 and t.xcor()<370+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#ff6b6b')

    if t.xcor()>350+380 and t.xcor()<370+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#800000')

    if t.xcor()>320+380 and t.xcor()<340+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('orange')

    if t.xcor()>320+380 and t.xcor()<340+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#ff914d')

    if t.xcor()>320+380 and t.xcor()<340+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#874a00')

    if t.xcor()>290+380 and t.xcor()<310+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('yellow')

    if t.xcor()>290+380 and t.xcor()<310+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#fff291')

    if t.xcor()>290+380 and t.xcor()<310+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#ab9400')

    if t.xcor()>260+380 and t.xcor()<280+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('green')

    if t.xcor()>260+380 and t.xcor()<280+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#96ff98')

    if t.xcor()>260+380 and t.xcor()<280+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#1b4a25')

    if t.xcor()>230+380 and t.xcor()<250+380 and t.ycor()>300+40 and t.ycor()<320+40:
           t.fillcolor('#00ffea')

    if t.xcor()>230+380 and t.xcor()<250+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#96e3ff')

    if t.xcor()>230+380 and t.xcor()<250+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#007a7a')

    if t.xcor()>200+380 and t.xcor()<220+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('blue')

    if t.xcor()>200+380 and t.xcor()<220+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#a296ff')

    if t.xcor()>200+380 and t.xcor()<220+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#1f2163')

    if t.xcor()>170+380 and t.xcor()<190+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('purple')

    if t.xcor()>170+380 and t.xcor()<190+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#d085ff')

    if t.xcor()>170+380 and t.xcor()<190+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#4a2249')

    if t.xcor()>140+380 and t.xcor()<160+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('violet')

    if t.xcor()>140+380 and t.xcor()<160+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#f6c4ff')

    if t.xcor()>140+380 and t.xcor()<160+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#935a94')

    if t.xcor()>110+380 and t.xcor()<130+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('pink')

    if t.xcor()>110+380 and t.xcor()<130+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.fillcolor('#ffe8e8')

    if t.xcor()>110+380 and t.xcor()<130+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#a6748d')

    if t.xcor()>80+380 and t.xcor()<100+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('#ffffff')

    if t.xcor()>80+380 and t.xcor()<100+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#dedede')

    if t.xcor()>50+380 and t.xcor()<70+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('#bdbdbd')

    if t.xcor()>50+380 and t.xcor()<70+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.fillcolor('#929292')

    if t.xcor()>20+380 and t.xcor()<40+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.fillcolor('#666666')

    if t.xcor()>20+380 and t.xcor()<40+380 and t.ycor()>270+40 and t.ycor()<290+40:
        t.fillcolor('#000000')

    if t.xcor()>65+380 and t.xcor()<100+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка x 3
        t.fillcolor('#8c5934')

    if t.xcor()>20+380 and t.xcor()<55+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка x 3
        t.fillcolor('#eddacc')

       #большие кнопки     
        #я устал!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    if t.xcor()>343 and t.xcor()<383 and t.ycor()>353 and t.ycor()<393:
        t.fillcolor('#d0ff00')

    if t.xcor()>343 and t.xcor()<383 and t.ycor()>307 and t.ycor()<347:
        t.fillcolor('#ff0077')

    if t.xcor()>297 and t.xcor()<337 and t.ycor()>353 and t.ycor()<393:
        t.fillcolor('#a200ff')

    if t.xcor()>297 and t.xcor()<337 and t.ycor()>307 and t.ycor()<347:
        t.fillcolor('#ff00dd')

    if t.xcor()>251 and t.xcor()<291 and t.ycor()>307 and t.ycor()<347:
        t.fillcolor('#00ffe5')

    if t.xcor()>251 and t.xcor()<291 and t.ycor()>353 and t.ycor()<393:
        t.fillcolor('#00ff9d')

    if t.xcor()>205 and t.xcor()<245 and t.ycor()>307 and t.ycor()<347:
        t.fillcolor('#ff4400')

    if t.xcor()>205 and t.xcor()<245 and t.ycor()>353 and t.ycor()<393:
        t.fillcolor('#575704')



def pencolor():
    if t.xcor()>350+380 and t.xcor()<370+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('red')
    
    if t.xcor()>350+380 and t.xcor()<370+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#ff6b6b')

    if t.xcor()>350+380 and t.xcor()<370+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#800000')

    if t.xcor()>320+380 and t.xcor()<340+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('orange')

    if t.xcor()>320+380 and t.xcor()<340+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#ff914d')

    if t.xcor()>320+380 and t.xcor()<340+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#874a00')

    if t.xcor()>290+380 and t.xcor()<310+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('yellow')

    if t.xcor()>290+380 and t.xcor()<310+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#fff291')

    if t.xcor()>290+380 and t.xcor()<310+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#ab9400')

    if t.xcor()>260+380 and t.xcor()<280+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('green')

    if t.xcor()>260+380 and t.xcor()<280+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#96ff98')

    if t.xcor()>260+380 and t.xcor()<280+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#1b4a25')

    if t.xcor()>230+380 and t.xcor()<250+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('#00ffea')

    if t.xcor()>230+380 and t.xcor()<250+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#96e3ff')

    if t.xcor()>230+380 and t.xcor()<250+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#007a7a')

    if t.xcor()>200+380 and t.xcor()<220+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('blue')

    if t.xcor()>200+380 and t.xcor()<220+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#a296ff')

    if t.xcor()>200+380 and t.xcor()<220+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#1f2163')

    if t.xcor()>170+380 and t.xcor()<190+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('purple')

    if t.xcor()>170+380 and t.xcor()<190+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#d085ff')

    if t.xcor()>170+380 and t.xcor()<190+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#4a2249')

    if t.xcor()>140+380 and t.xcor()<160+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('violet')

    if t.xcor()>140+380 and t.xcor()<160+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#f6c4ff')

    if t.xcor()>140+380 and t.xcor()<160+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#935a94')

    if t.xcor()>110+380 and t.xcor()<130+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('pink')

    if t.xcor()>110+380 and t.xcor()<130+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка 3
        t.pencolor('#ffe8e8')

    if t.xcor()>110+380 and t.xcor()<130+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#a6748d')

    if t.xcor()>80+380 and t.xcor()<100+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('#ffffff')

    if t.xcor()>80+380 and t.xcor()<100+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#dedede')

    if t.xcor()>50+380 and t.xcor()<70+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('#bdbdbd')

    if t.xcor()>50+380 and t.xcor()<70+380 and t.ycor()>270+40 and t.ycor()<290+40:#строка 2
        t.pencolor('#929292')

    if t.xcor()>20+380 and t.xcor()<40+380 and t.ycor()>300+40 and t.ycor()<320+40:
        t.pencolor('#666666')

    if t.xcor()>20+380 and t.xcor()<40+380 and t.ycor()>270+40 and t.ycor()<290+40:# строка 2
        t.pencolor('#000000')

    if t.xcor()>65+380 and t.xcor()<100+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка x 3
        t.pencolor('#8c5934')

    if t.xcor()>20+380 and t.xcor()<55+380 and t.ycor()>300+70 and t.ycor()<320+70:#строка x 3
        t.pencolor('#eddacc')

       #большие кнопки     
        #я устал!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    if t.xcor()>343 and t.xcor()<383 and t.ycor()>353 and t.ycor()<393:
        t.pencolor('#d0ff00')

    if t.xcor()>343 and t.xcor()<383 and t.ycor()>307 and t.ycor()<347:
        t.pencolor('#ff0077')

    if t.xcor()>297 and t.xcor()<337 and t.ycor()>353 and t.ycor()<393:
        t.pencolor('#a200ff')

    if t.xcor()>297 and t.xcor()<337 and t.ycor()>307 and t.ycor()<347:
        t.pencolor('#ff00dd')

    if t.xcor()>251 and t.xcor()<291 and t.ycor()>307 and t.ycor()<347:
        t.pencolor('#00ffe5')

    if t.xcor()>251 and t.xcor()<291 and t.ycor()>353 and t.ycor()<393:
        t.pencolor('#00ff9d')

    if t.xcor()>205 and t.xcor()<245 and t.ycor()>307 and t.ycor()<347:
        t.pencolor('#ff4400')

    if t.xcor()>205 and t.xcor()<245 and t.ycor()>353 and t.ycor()<393:
        t.pencolor('#575704')

lego51515=0
lego515152=0

def vip_mode():
    global lego51515
    if lego51515==0:
        lego51515=lego51515+1
    else:
        lego51515=lego51515-1
    return lego51515


def turtle_2(x,y):
    if lego51515==1:
        if y>290:
           r.up()
           r.goto(x,y)
           r.down()
        elif r.ycor()>290:
           r.up()
           r.goto(x,y)
           r.down()
        else:
           r.goto(x,y)

        if r.xcor()>350+380 and r.xcor()<370+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('red')
                r.pencolor('red')

        if r.xcor()>350+380 and r.xcor()<370+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#ff6b6b')
                r.pencolor('#ff6b6b')

        if r.xcor()>350+380 and r.xcor()<370+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#800000')
                r.pencolor('#800000')

        if r.xcor()>320+380 and r.xcor()<340+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('orange')
                r.pencolor('orange')

        if r.xcor()>320+380 and r.xcor()<340+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#ff914d')
                r.pencolor('#ff914d')

        if r.xcor()>320+380 and r.xcor()<340+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#874a00')
                r.pencolor('#874a00')

        if r.xcor()>290+380 and r.xcor()<310+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('yellow')
                r.pencolor('yellow')

        if r.xcor()>290+380 and r.xcor()<310+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#fff291')
                r.pencolor('#fff291')

        if r.xcor()>290+380 and r.xcor()<310+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#ab9400')
                r.pencolor('#ab9400')

        if r.xcor()>260+380 and r.xcor()<280+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('green')
                r.pencolor('green')

        if r.xcor()>260+380 and r.xcor()<280+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#96ff98')
                r.pencolor('#96ff98')

        if r.xcor()>260+380 and r.xcor()<280+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#1b4a25')
                r.pencolor('#1b4a25')

        if r.xcor()>230+380 and r.xcor()<250+380 and r.ycor()>300+40 and r.ycor()<320+40:
                   r.fillcolor('#00ffea')
                   r.pencolor('#00ffea')

        if r.xcor()>230+380 and r.xcor()<250+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#96e3ff')
                r.pencolor('#96e3ff')

        if r.xcor()>230+380 and r.xcor()<250+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#007a7a')
                r.pencolor('#007a7a')

        if r.xcor()>200+380 and r.xcor()<220+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('blue')
                r.pencolor('blue')

        if r.xcor()>200+380 and r.xcor()<220+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#a296ff')
                r.pencolor('#a296ff')

        if r.xcor()>200+380 and r.xcor()<220+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#1f2163')
                r.pencolor('#1f2163')

        if r.xcor()>170+380 and r.xcor()<190+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('purple')
                r.pencolor('purple')

        if r.xcor()>170+380 and r.xcor()<190+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#d085ff')
                r.pencolor('#d085ff')

        if r.xcor()>170+380 and r.xcor()<190+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#4a2249')
                r.pencolor('#4a2249')

        if r.xcor()>140+380 and r.xcor()<160+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('violet')
                r.pencolor('violet')

        if t.xcor()>140+380 and r.xcor()<160+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#f6c4ff')
                r.pencolor('#f6c4ff')

        if r.xcor()>140+380 and r.xcor()<160+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#935a94')
                r.ppencolor('#935a94')

        if r.xcor()>110+380 and r.xcor()<130+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('pink')
                r.pencolor('pink')

        if r.xcor()>110+380 and r.xcor()<130+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка 3
                r.fillcolor('#ffe8e8')
                r.pencolor('#ffe8e8')

        if r.xcor()>110+380 and r.xcor()<130+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#a6748d')
                r.pencolor('#a6748d')

        if r.xcor()>80+380 and r.xcor()<100+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('#ffffff')
                r.pencolor('#ffffff')

        if r.xcor()>80+380 and r.xcor()<100+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#dedede')
                r.pencolor('#dedede')

        if r.xcor()>50+380 and r.xcor()<70+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('#bdbdbd')
                r.pencolor('#bdbdbd')

        if r.xcor()>50+380 and r.xcor()<70+380 and r.ycor()>270+40 and r.ycor()<290+40:#строка 2
                r.fillcolor('#929292')
                r.pencolor('#929292')

        if r.xcor()>20+380 and r.xcor()<40+380 and r.ycor()>300+40 and r.ycor()<320+40:
                r.fillcolor('#666666')
                r.pencolor('#666666')

        if r.xcor()>20+380 and r.xcor()<40+380 and r.ycor()>270+40 and r.ycor()<290+40:
                r.fillcolor('#000000')
                r.pencolor('#000000')

        if r.xcor()>65+380 and r.xcor()<100+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка x 3
                r.fillcolor('#8c5934')
                r.pencolor('#8c5934')

        if r.xcor()>20+380 and r.xcor()<55+380 and r.ycor()>300+70 and r.ycor()<320+70:#строка x 3
                r.fillcolor('#eddacc')
                r.pencolor('#eddacc')

       #большие кнопки     
        #я устал!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

        if r.xcor()>343 and r.xcor()<383 and r.ycor()>353 and r.ycor()<393:
                r.fillcolor('#d0ff00')
                r.pencolor('#d0ff00')

        if r.xcor()>343 and r.xcor()<383 and r.ycor()>307 and r.ycor()<347:
                r.fillcolor('#ff0077')
                r.pencolor('#ff0077')

        if r.xcor()>297 and r.xcor()<337 and r.ycor()>353 and r.ycor()<393:
                r.fillcolor('#a200ff')
                r.pencolor('#a200ff')
                

        if r.xcor()>297 and r.xcor()<337 and r.ycor()>307 and r.ycor()<347:
                r.fillcolor('#ff00dd')
                r.pencolor('#ff00dd')

        if r.xcor()>251 and r.xcor()<291 and r.ycor()>307 and r.ycor()<347:
                r.fillcolor('#00ffe5')
                r.pencolor('#00ffe5')

        if r.xcor()>251 and r.xcor()<291 and r.ycor()>353 and r.ycor()<393:
                r.fillcolor('#00ff9d')
                r.pencolor('#00ff9d')

        if r.xcor()>205 and r.xcor()<245 and r.ycor()>307 and r.ycor()<347:
                r.fillcolor('#ff4400')
                r.pencolor('#ff4400')

        if r.xcor()>205 and r.xcor()<245 and r.ycor()>353 and r.ycor()<393:
                r.fillcolor('#575704')
                r.pencolor('#575704')

def stirka_vip_1():
     global lego515152
     if lego515152==0:
        lego515152+=1
        print(lego515152)
     else:
        lego515152-=1
     return lego515152

x11=0
y11=0

def stirka_vip_2(x,y):
     global lego515152
     print(lego515152)
     if lego515152==1:
        lego515152+=1
        global x11
        global y11
        print(x11,y11)
        x11=x
        y11=y
        print(x11,y11,x,y)
        r2.goto(x,y)
        r2.fillcolor('#ffffff')
        r2.begin_fill()
          
def stirka_vip_3(x,y):
    global x11
    global y11
    global lego515152
    print(x,y)
    print(x11,y11)
    if lego515152==2:
        r2.goto(x,y11)
        print(x11,y11)
        r2.goto(x,y)
        r2.goto(x11,y)
        r2.goto(x11,y11)
        r2.end_fill()
        x11=0
        y11=0
        lego515152-=2
         
         

  

def forward():
        if t.ycor()>290:
            t.up()
            t.forward(10)
        else:
          t.forward(10)

def left():
    t.left(5)

def right():
    t.right(5)

def up():
    t.up()
    r.up()

def down():
    t.down()
    r.down()

def zakrasit_fon():#
    t.up()
    t.goto(-1000,298)
    t.down()
    t.begin_fill()
    t.goto(1000,298)
    t.goto(1000,-1000)
    t.goto(-1000,-1000)
    t.goto(-1000,298)
    t.end_fill()
    t.fillcolor('#000000')
    t.pencolor('#000000')
    t.up()
    t.goto(0,0)
    t.down()

def begin_fill():#
    t.begin_fill()
    r.begin_fill()

def obnulenie():#
    t.up()
    t.goto(-1000,298)
    t.down()
    t.fillcolor('#ffffff')
    t.pencolor('#ffffff')
    t.begin_fill()
    t.goto(1000,298)
    t.goto(1000,-1000)
    t.goto(-1000,-1000)
    t.goto(-1000,298)
    t.end_fill()
    t.fillcolor('#000000')
    t.pencolor('#000000')
    t.up()
    t.goto(0,0)
    t.down()

def end_fill():#
    t.end_fill()
    r.end_fill()

def stirka():#
    if t.ycor()<290:
        t.pencolor('#ffffff')
        t.dot(15)
    if r.ycor()<290:
        r.pencolor('#ffffff')
        r.dot(15)

def pero_plus():#
    if t.pensize()==0.5:
        t.pensize(1.5)
    else:
        if t.pensize()==1.5:
         t.pensize(2.5)
        else:
          if t.pensize()==2.5:
            t.pensize(3.5)
          else:
              if t.pensize()==3.5:
                 t.pensize(4.5)
              else:
                    if t.pensize()==4.5:
                       t.pensize(5.5)
                    else:
                       if t.pensize()==5.5:
                           t.pensize(6.5)
                       else:
                          if t.pensize()==6.5:
                              t.pensize(7.5)
                          else:
                              if t.pensize()==7.5:
                                  t.pensize(8.5)
                              else:
                                  if t.pensize()==8.5:
                                      t.pensize(9.5)
                                  else:
                                      if t.pensize()==9.5:
                                          t.pensize(10.5)

    if r.pensize()==0.5:
        r.pensize(1.5)
    else:
        if r.pensize()==1.5:
         r.pensize(2.5)
        else:
          if r.pensize()==2.5:
            r.pensize(3.5)
          else:
              if r.pensize()==3.5:
                 r.pensize(4.5)
              else:
                    if r.pensize()==4.5:
                       r.pensize(5.5)
                    else:
                       if r.pensize()==5.5:
                           r.pensize(6.5)
                       else:
                          if r.pensize()==6.5:
                              r.pensize(7.5)
                          else:
                              if r.pensize()==7.5:
                                  r.pensize(8.5)
                              else:
                                  if r.pensize()==8.5:
                                      r.pensize(9.5)
                                  else:
                                      if r.pensize()==9.5:
                                          r.pensize(10.5)


def pero_minus():#
    if t.pensize()==10.5:
        t.pensize(9.5)
    else:
        if t.pensize()==9.5:
            t.pensize(8.5)
        else:
            if t.pensize()==8.5:
                t.pensize(7.5)
            else:
                if t.pensize()==7.5:
                    t.pensize(6.5)
                else:
                    if t.pensize()==6.5:
                        t.pensize(5.5)
                    else:
                        if t.pensize()==5.5:
                            t.pensize(4.5)
                        else:
                            if t.pensize()==4.5:
                                t.pensize(3.5)
                            else:
                                if t.pensize()==3.5:
                                    t.pensize(2.5)
                                else:
                                    if t.pensize()==2.5:
                                        t.pensize(1.5)
                                    else:
                                       if t.pensize()==1.5:
                                        t.pensize(0.5)
    if r.pensize()==10.5:
        r.pensize(9.5)
    else:
        if r.pensize()==9.5:
            r.pensize(8.5)
        else:
            if r.pensize()==8.5:
                r.pensize(7.5)
            else:
                if r.pensize()==7.5:
                    r.pensize(6.5)
                else:
                    if r.pensize()==6.5:
                        r.pensize(5.5)
                    else:
                        if r.pensize()==5.5:
                            r.pensize(4.5)
                        else:
                            if r.pensize()==4.5:
                                r.pensize(3.5)
                            else:
                                if r.pensize()==3.5:
                                    r.pensize(2.5)
                                else:
                                    if r.pensize()==2.5:
                                        r.pensize(1.5)
                                    else:
                                       if r.pensize()==1.5:
                                        r.pensize(0.5)



w.listen()
w.onkey(forward, 'space')
w.onclick(turtle_2,1)
w.onkey(stirka_vip_1,'k')
w.onclick(stirka_vip_2,2)
w.onclick(stirka_vip_3,3)
w.onkey(vip_mode,'~')
w.onkey(obnulenie, '%')
w.onkey(begin_fill, 'n')
w.onkey(stirka, 'a')
w.onkey(end_fill, 'e')
w.onkey(up, 'Up')
w.onkey(down, 'Down')
w.onkey(zakrasit_fon, 's')
w.onkey(pero_plus, '=')
w.onkey(pero_minus, '-')
w.onkey(fillcolor, 'f')
w.onkey(pencolor, 'p')
w.onkey(left, 'Left')
w.onkey(right, 'Right')

w.mainloop()