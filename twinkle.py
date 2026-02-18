import tkinter as tk
from tkinter import *
root =tk.Tk(className='Poem by Buikem')
root.config = background = 'Purple'
root.geometry = '700x600'

Label(root,  text='Twinkle Twinkle little star', activebackground='Yellow', bg= 'Pink',font=('Arial', 16,),justify=CENTER).pack()
Label(root, text='How I wonder what you are', justify=CENTER).pack()
Label(root, text="Up above the bright blue sky",justify=CENTER).pack()
Label(root, text='Like a Diamond in the sky', justify=CENTER).pack()
root.mainloop()


