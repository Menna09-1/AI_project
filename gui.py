import tkinter as tk                        #maktba ll windows fe python
from core import is_solvable               
from bfs_dfs import bfs, dfs                
from ids_search import ids                 
from ucs_search import ucs                  

path = []                                   # b3mel intial states ll tagroba
step = 0                               
size1 = 4
size2 = 3

window = tk.Tk()                            #h3mel ek window nafsha
window.title("Water Jug Solver")            # 3enwan el window mn fo2

tk.Label(window, text="Jug 1:").grid(row=0, column=0)      #nebda2 el filling bta3 el window de kelmt jug1
box1 = tk.Entry(window, width=5)            #box hytketb feh hgm jug1
box1.insert(0, "4")                         # b7ot feh r2m el initial state 34an mub2a4 fady 
box1.grid(row=0, column=1)                  # b7oth fo2 fe awl el window
tk.Label(window, text="Jug 2:").grid(row=0, column=2)      
box2 = tk.Entry(window, width=5)            # box hytketb feh hgm jug2
box2.insert(0, "3")                         # b7ot feh r2m el initial state 34an mub2a4 fady 
box2.grid(row=0, column=3)                  #  b7oth fo2 fe awl el window
tk.Label(window, text="Target:").grid(row=0, column=4)      
box3 = tk.Entry(window, width=5)            # box hytketb feh el Target
box3.insert(0, "2")                         # b7ot feh r2m el initial state 34an mub2a4 fady 
box3.grid(row=0, column=5)                  # b7oth fo2 fe awl el window

canvas = tk.Canvas(window, width=360, height=300, bg="pink")   # el background elly hytresm 3aleha 
canvas.grid(row=2, column=0, columnspan=6)  # b7otha ta7t el boxs bta3 el ar2am

message = tk.Label(window, text="Choose an algorithm", font=("Arial", 12))
message.grid(row=3, column=0, columnspan=6)


def draw(a, b):                             # function htersm el two jugs w t7ot fehom
    canvas.delete("all")                    # afady el canvas mn elrasm el2adem
    scale = 200 / max(size1, size2)         # kam pixel le kol liter akber wahed 200
    canvas.create_rectangle(60, 250 - a * scale, 140, 250, fill="hotpink")    #el maya fe jug1
    canvas.create_rectangle(60, 250 - size1 * scale, 140, 250, width=3)       #el box nafso
    canvas.create_text(100, 270, text="Jug 1: " + str(a) + " / " + str(size1)) #el kalam elly ta7t el box  
    canvas.create_rectangle(220, 250 - b * scale, 300, 250, fill="hotpink")   #el maya fe jug2
    canvas.create_rectangle(220, 250 - size2 * scale, 300, 250, width=3)      #el box nafso
    canvas.create_text(260, 270, text="Jug 2: " + str(b) + " / " + str(size2))  #el kalam elly ta7t el box  


def run(algorithm):                         # function ht48l el algo elly etb3tlha
    global path, step, size1, size2         # ht8yer el intial states elly fe elawel belly el user hyd5lh
    text1 = box1.get()                      # elly maktob fe box 1 (jug1)
    text2 = box2.get()                      #elly maktob fe box 2 (jug2) 
    text3 = box3.get()                      # elly maktob fe box 3 (target)
    
    #low el user m4 7aatet r2m
    if not (text1.isdigit() and text2.isdigit() and text3.isdigit()):   
        message.config(text="Please enter whole numbers only")          
        return  
    #lma yd5ol ar2AM 
    size1 = int(text1)  #b7wel el inputs l integers                   
    size2 = int(text2)
    target = int(text3)
    #law el ar2am feha 0 m4 hynfa3
    if size1 == 0 or size2 == 0 or target == 0: 
        message.config(text="Numbers must be bigger than 0")            
        return                            
    #nebd2 el steps
    path = []                              
    step = 0                                # arga2 l step 1
    draw(0, 0)                              # arsm el boxs fadya
    # law el ar2am mlha4 7l
    if not is_solvable(size1, size2, target):      
        message.config(text="No solution for these numbers!")           
        return   
    #law tmam kol 7aga abda a48l el algo
    path, expanded = algorithm(size1, size2, target)    
    message.config(text="Solved in " + str(len(path) - 1) + " steps. Press Next step")   

#h3ml function l kol algo tnady 3aleh 34an a3meloh recall ta7t fe el zraier
def run_bfs():                              
    run(bfs)
def run_dfs():                              
    run(dfs)
def run_ids():                              
    run(ids)
def run_ucs():                              
    run(ucs)


def next_step():                            # zorar yodeny llel next step
    global step                             # hn8yar el step elly kanet el owla
    #law mafe4 step tanya
    if len(path) == 0 or step >= len(path) - 1:    
        return                              #5las keda
    #law lesa fe steps tanya 
    step = step + 1                         #haro7 ll step elly ba3dha
    state = path[step][0]                   
    action = path[step][1]                 
    amount = path[step][2]                
    draw(state[0], state[1])                #arsem el states el gededa ba3d ma 3mlna action
    text = "Step " + str(step) + ": " + action + " (" + str(amount) + " L)"   #baakteb eh el action elly 7asal 
    #law de a5er step
    if step == len(path) - 1:              
        text = text + "  - Goal reached!"  
    message.config(text=text)               


def restart():                              # zorar el restart
    global step                             # arga3 l step 0 w arsem el boxs
    step = 0                               
    draw(0, 0)                             

#el zraier elly el user hy5tar menha el algo
tk.Button(window, text="BFS", command=run_bfs).grid(row=1, column=0)         
tk.Button(window, text="DFS", command=run_dfs).grid(row=1, column=1)          
tk.Button(window, text="IDS", command=run_ids).grid(row=1, column=2)          
tk.Button(window, text="UCS", command=run_ucs).grid(row=1, column=3)          
tk.Button(window, text="Next step", command=next_step).grid(row=1, column=4)  
tk.Button(window, text="Restart", command=restart).grid(row=1, column=5)      

draw(0, 0)  #arsm el boxs fadya fe elawel                              
window.mainloop()   #5aly el windo 48ala l7d ma el user y2flha                        