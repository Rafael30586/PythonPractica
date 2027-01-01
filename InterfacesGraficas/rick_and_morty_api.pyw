from tkinter import *
from PIL import ImageTk,Image
import json
import requests

root = Tk()
root.title("Aprender a codear en Codemy.com")
root.geometry("400x400")

try:
    api_request = requests.get("https://rickandmortyapi.com/api/character?page=4")
    api = json.loads(api_request.content)
except Exception as e:
    api = "Error"

# my_img1 = ImageTk.PhotoImage(Image.open(api['results'][0]['image']))


myLabel = Label(root, text=api['results'][0]['image'])
myLabel.pack()

 

root.mainloop()