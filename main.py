from tkinter import* #GUI Module
from tkinter import ttk
from PIL import Image,ImageTk #Handle image


class FaceRecognition:
    def __init__(self,root):  
        #Initialize main window
        self.root = root
        self.root.geometry("1920x1080+0+0") #Window size
        self.root.title("Smart Attendance System")  



        #load and resize image (PIL Format)
        img1 = Image.open(r"D:\face recognition\images/4.jpg")           #LEFT IMAGE
        img1 =img1.resize((640,130))
        self.photoimg1 = ImageTk.PhotoImage(img1) #convert img for Tkinter format(Does not support Pillows img format)

        #Label -> Container for img,text,icon
        #create and place label
        label1 = Label(self.root,image=self.photoimg1)#widget to display contenton GUI(Static Display Element) 
        label1.place(x=0,y=0,width=640,height=130)



        
        img2 = Image.open(r"D:\face recognition\images/3.jpg")           #CENTER IMAGE
        img2 =img2.resize((640,130))
        self.photoimg2 = ImageTk.PhotoImage(img2)

        label2 = Label(self.root,image=self.photoimg2)
        label2.place(x=640,y=0,width=640,height=130)



        
        img3 = Image.open(r"D:\face recognition\images/2.png")           #RIGHT IMAGE
        img3 =img3.resize((640,130))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        label3 = Label(self.root,image=self.photoimg3)
        label3.place(x=1280,y=0,width=640,height=130)



        img4 = Image.open(r"D:\face recognition\images/1.jpg")           #BG IMAGE
        img4 =img4.resize((1920,950))
        self.photoimg4 = ImageTk.PhotoImage(img4)

        label4 = Label(self.root,image=self.photoimg4)
        label4.place(x=0,y=130,width=1920,height=950)

        title4 = Label(label4,text="Smart Attendance System",font=("times new roman",35,"bold"),bg="white",fg="red")    #BG img title
        title4.place(x=0,y=0,width=1920,height=45)



        img5 = Image.open(r"D:\face recognition\images/4.jpg")           #BUTTON TOP 1
        img5 =img5.resize((220,220))
        self.photoimg5 = ImageTk.PhotoImage(img5)

        button1 = Button(label4,image=self.photoimg5,cursor="hand2")
        button1.place(x=150,y=100,width=220,height=220)

        button1_1 = Button(label4,text="Button 1",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        button1_1.place(x=150,y=300,width=220,height=40)





        img6 = Image.open(r"D:\face recognition\images/4.jpg")           #BUTTON TOP 2
        img6 =img6.resize((220,220))
        self.photoimg6 = ImageTk.PhotoImage(img6)

        button2 = Button(label4,image=self.photoimg6,cursor="hand2")
        button2.place(x=620,y=100,width=220,height=220)

        button2_1 = Button(label4,text="Button 2",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        button2_1.place(x=620,y=300,width=220,height=40)






        img7 = Image.open(r"D:\face recognition\images/4.jpg")           #BUTTON TOP 3
        img7 =img7.resize((220,220))
        self.photoimg7 = ImageTk.PhotoImage(img7)

        button3 = Button(label4,image=self.photoimg7,cursor="hand2")
        button3.place(x=1080,y=100,width=220,height=220)

        button3_1 = Button(label4,text="Button 3",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        button3_1.place(x=1080,y=300,width=220,height=40)







        img8 = Image.open(r"D:\face recognition\images/4.jpg")           #BUTTON TOP 4
        img8 =img8.resize((220,220))
        self.photoimg8 = ImageTk.PhotoImage(img8)

        button4 = Button(label4,image=self.photoimg8,cursor="hand2")
        button4.place(x=1550,y=100,width=220,height=220)

        button4_1 = Button(label4,text="Button 4",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        button4_1.place(x=1550,y=300,width=220,height=40)







        img9 = Image.open(r"D:\face recognition\images/4.jpg")           #BUTTON BOTTOM 1
        img9 =img9.resize((220,220))
        self.photoimg9 = ImageTk.PhotoImage(img9)

        button5 = Button(label4,image=self.photoimg9,cursor="hand2")
        button5.place(x=150,y=400,width=220,height=220)

        button5_1 = Button(label4,text="Button 5",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        button5_1.place(x=150,y=600,width=220,height=40)





        img10 = Image.open(r"D:\face recognition\images/4.jpg")           #BUTTON BOTTOM 2
        img10 =img10.resize((220,220))
        self.photoimg10 = ImageTk.PhotoImage(img10)

        button6 = Button(label4,image=self.photoimg10,cursor="hand2")
        button6.place(x=620,y=400,width=220,height=220)

        button6_1 = Button(label4,text="Button 6",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        button6_1.place(x=620,y=600,width=220,height=40)






        img11 = Image.open(r"D:\face recognition\images/4.jpg")           #BUTTON BOTTOM 3
        img11 =img11.resize((220,220))
        self.photoimg11 = ImageTk.PhotoImage(img11)

        button7 = Button(label4,image=self.photoimg11,cursor="hand2")
        button7.place(x=1080,y=400,width=220,height=220)

        button7_1 = Button(label4,text="Button 7",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        button7_1.place(x=1080,y=600,width=220,height=40)







        img12 = Image.open(r"D:\face recognition\images/4.jpg")           #BUTTON BOTTOM 4
        img12 =img12.resize((220,220))
        self.photoimg12 = ImageTk.PhotoImage(img12)

        button8 = Button(label4,image=self.photoimg12,cursor="hand2")
        button8.place(x=1550,y=400,width=220,height=220)

        button8_1 = Button(label4,text="Button 8",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        button8_1.place(x=1550,y=600,width=220,height=40)



  

































#MAIN EXECUTION : Create window and run app
if __name__=="__main__":
    root=Tk() #create Tkinter root window
    obj = FaceRecognition(root) #Create instance for class
    root.mainloop() #Run event Loop