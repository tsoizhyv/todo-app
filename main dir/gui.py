import functions
import FreeSimpleGUI as sg

label= sg.Text("Type in a to-do")
input_textbox = sg.InputText(tooltip= "Enter todo")
add_button = sg.Button("Add")

window= sg.Window("My To-Do App", layout=[[label], [input_textbox, add_button]])
window.read()
window.close()