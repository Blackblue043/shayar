import random as r
print("---***THE GAME OF CHANCE***---")
print("  ---***GUESS THE WORD***---")
w="1.THERE WILL BE 4 PLAYERS."
u="2.EACH PLAYER WILL GET 6 CHANCES."
v="3.IF THE SCORE GENERATED WILL BE 8 THEN YOU WILL BE OUT."
p="4.NORMAL PONTS WILL BE: 1,2,3,4,6. "
q="5.THE ARE TWO BONUS POINT 1 AND 2,\n WHICH ARE COMBINED WITH YOUR SCORE.\n6:THE COMBINED SCORRE W>
print("RULES:",w,u,v,p,q,sep="\n")
a=[]
y={}
m=[]
for i in range(1,5):#names
    b=input(f"ENTER THE NAME OF THE PLAYER WHO WILL PLAY AS {i}: ")
    s=b.upper()
    a.append(s)
#process
for i in range(4):
    X=input("ENTER 1 TO PLAY: ")
    if X!="1":
        print("---***GO BACK TO NURSERY AND LEARN TO UNDERSTAND INSTRUCTION***---")
        continue
    e=[]
    for j in range(6):
        z=r.randrange(0,9)
        if j==0:
            b=input(f"{a[i]}, ENTER TO GET YOUR FIRST SCORE: ")
        else:
            input("PRESS ENTER")
        if z==0:
            print("YOUR SCORRE IS 0. BETTER LUCK NEXT TIME")
        elif z<5:
            print(f"YOU SCORED {z} POINTS.")
        elif z==8:
            print("YOU ARE OUT. THE GENTERATED SCORE IS 8.\n BETTER LUCK NEXT TIME.")
            break
        elif z==7:
                print("CONGRATS YOU SCORED 7 POINTS. 6 NORMAL AND 1 BONUS.")
        elif z==5:
            print("CONGRATS YOU SCORED 5 POINTS, 4 NORMAL AND 1 BONUS ")
        elif z==6:
            print("CONGRATS YOU SCORED 6 POINTS.")
        e.append(z)
    f=sum(e)
    y[a[i]]=f
for i in range(1,5):
    if y!=False:
        x=max(y)
        print(f"POSITION {i}:{x} WITH {y[x]} POINTS.")
        del y[x]
print("---***THANKS FOR PLAYING***---")