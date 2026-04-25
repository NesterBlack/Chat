import tkinter
import tkinter as tk
import os
from tkinter import filedialog
import socket
import pickle

def on_rectangle_click(event):
    print("Rectangle clicked")

def draw_round_rect(canvas, x1, y1, x2, y2, radius=25, color=(0,0,0), **kwargs):
    points = [x1+radius, y1, x2-radius, y1, x2, y1, x2, y1+radius,
              x2, y2-radius, x2, y2, x2-radius, y2, x1+radius, y2,
              x1, y2, x1, y2-radius, x1, y1+radius, x1, y1]
    canvas.create_polygon(points, **kwargs, smooth=True, fill="#%02x%02x%02x"%color)

class Message:
    def __init__(self, author, text, id):
        self.author = author
        self.text = text
        self.message_id = id
class MessageAU:
    def __init__(self, author):
        self.author = author

class ClientMethod:
    def __init__(self, root: tkinter.Tk, client: socket.socket):
        self.client = client
        self.root = root

        self.my_name = "Moderator"
        self.state = "name_input"
        self.offset = 0

        self.massages = []
        self.all_rooms = {}
        self.room_name = None

        self.current_files_path = tuple()

        self.inputServerName = None
        self.inputName = None
        self.greate = None
        self.label_name = None
        self.roomL = None
        self.leaveB = None
        self.sendB = None
        self.getFileB = None
        self.inputLine = None
        self.inputName = None
        self.inputServerName = None

        self.label_Name = tk.Label(root, text="your name")
        self.label_Name.place(relx=0.45, rely=.45)

        self.inputName = tk.Entry(root, width=55)
        self.inputName.place(relx=0, rely=.5)

        self.greate = tk.Button(root, text="Greate", command=self.new_name)
        self.greate.place(relx=.875, rely=.495)

    def draw(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        if self.state == "pr_chat":
            self.inputLine = tk.Entry(self.root, width=50)
            self.sendB = tk.Button(self.root, text="Send", command=self.get_input)
            self.getFileB = tk.Button(self.root, text="File", command=self.get_file)
            self.leaveB = tk.Button(self.root, text="Leave", command=self.leave_server)

            self.inputLine.place(relx=0, rely=.9)
            self.sendB.place(relx=.875, rely=.895)
            self.getFileB.place(relx=.800, rely=.895)
            self.leaveB.place(relx=.9)

            self.roomL = tk.Label(self.root, text=self.room_name, anchor="n", font=("Arial", 11))
            self.roomL.place(relx=0.5, rely=0)

            canvas = tk.Canvas(self.root, width=400, height=475, bg="#%02x%02x%02x" % (240, 240, 240))
            canvas.place(y=25)
            if self.current_files_path:
                file_group_tag = "file_rect"
                draw_round_rect(canvas, 0, 0, 100, 100,25, (150,150,150), tags=file_group_tag)
                canvas.create_text(50, 30, text="Files", fill="white", font = ("Amiri", 20, "bold"), tags=file_group_tag)
                canvas.create_text(50, 60, text=f"{len(self.current_files_path)} files", fill="white", font = ("Amiri", 12, "bold"), tags=file_group_tag)
                canvas.move(file_group_tag, 20, 300)

            y = 0

            #bad check file or not ----------------------|
            for index, msg in enumerate(self.massages):# >----------|
                if type(msg) == Message and type(msg.text) == str:# <
                    try:
                        label = tk.Label(self.root, text=msg.text, font=("Arial", 9))
                    except AttributeError:
                        label = tk.Label(self.root, text=msg.author, font=("Arial", 11, "bold"))
                    if msg.author == self.my_name:
                        label.place(relx=1, y=y + self.offset + 20, anchor="ne", x=-10)
                    else:
                        label.place(relx=0, y=y + self.offset + 20, x=+10)
                    y += 10
                    if label.cget("font") == "Arial 11 bold":
                        y += 3
                else:
                    send_file_group_tag = "send_file_group_tag"
                    rect = draw_round_rect(canvas, 0, 0, 100, 100, 25, (150, 150, 150), tags=send_file_group_tag)

                    if msg.author == self.my_name:
                        x = 280
                    else:
                        x = 20

                    canvas.move(send_file_group_tag, x, y)

                    canvas.tag_bind(rect, "<Button-1>", on_rectangle_click)

        elif self.state == "name_input":
            self.label_name = tk.Label(self.root, text="your name")
            self.inputName = tk.Entry(self.root, width=55)
            self.greate = tk.Button(self.root, text="greate", command=self.new_name)

            self.label_name.place(relx=0.45, rely=.45)
            self.inputName.place(relx=0, rely=.5)
            self.greate.place(relx=.875, rely=.495)

        elif self.state == "menu":
            hostB = tk.Button(self.root, text="host", command=lambda: self.change_state("host"))
            joinB = tk.Button(self.root, text="join", command=lambda: self.change_state("join"))

            hostB.place(relx=.4, rely=.5)
            joinB.place(relx=.6, rely=.5)
        elif self.state == "host":
            self.label_name = tk.Label(self.root, text="server name")
            self.inputServerName = tk.Entry(self.root, width=55)
            self.greate = tk.Button(self.root, text="greate", command=self.host_server)

            self.label_name.place(relx=0.45, rely=.45)
            self.inputServerName.place(relx=0, rely=.5)
            self.greate.place(relx=.875, rely=.495)
        elif self.state == "join":
            x = 10
            y = 10
            buttons = list()
            for id_r in self.all_rooms:
                print(f"ID: {id_r}")
                btn = tk.Button(self.root, text=self.all_rooms[id_r], command=lambda id_r=id_r: self.join_server(id_r))
                print(btn)
                # print(btn.)
                buttons.append(btn)
            print(self.all_rooms, "rooms")
            for b in buttons:
                print(b)
                if x >= 380 - b.winfo_width():
                    x = 10
                    y += 25
                b.place(x=x, y=y)
                x += b.winfo_width() + 10

    def print_message(self, ):
        for msg in self.massages:
            try:
                print(msg.text, end=" ")
            except AttributeError:
                print(msg.author, end=" ")
        print()

    def change_state(self, state_new):
        self.state = state_new
        self.draw()
        if state_new == "join":
            self.client.send(pickle.dumps("/get_all_rooms"))

    def get_input(self, ):
        input = self.inputLine.get()

        if self.current_files_path:
            data = {}
            for path in self.current_files_path:
                if (os.path.exists((path))):
                    with open(path, "r", encoding="utf-8") as file:
                        data[os.path.basename(path)] = file.read()
            print(data)
            self.current_files_path = tuple()
            self.client.send(pickle.dumps(data))

        if input.split():
            data_input = input
            self.client.send(pickle.dumps(data_input))

        self.inputLine.delete(0, tk.END)

    def get_file(self,):
        self.current_files_path = filedialog.askopenfilenames(
            title="Select a file",
            filetypes=(("Python codes", "*.py"), ("All files", "*.*"))
        )

        if not self.current_files_path:
            self.current_files_path = None
        self.draw()

    def get_message(self, data):
        self.massages = data
        self.draw()
        print(data, "data")

    def key_press(self, event):
        if event.keycode == 13:
            if self.state == "name_input":
                self.new_name()
            elif self.state == "pr_chat":
                self.get_input()

    def scroll_chat(self, event: tkinter.Event):
        self.offset += (event.delta / abs(event.delta)) * 10
        self.draw()

    def new_name(self, ):
        self.my_name = self.inputName.get()
        if self.my_name.split():
            self.client.send(pickle.dumps("/state menu"))
            self.client.send(pickle.dumps(f"/name {self.my_name}"))
            self.state = "menu"
            self.draw()
        else:
            self.inputName.delete(0, tk.END)

    def host_server(self, ):
        server_name = self.inputServerName.get()
        self.client.send(pickle.dumps(f"/host_r {server_name}"))
        self.room_name = server_name
        self.change_state("pr_chat")

    def join_server(self, id_r):
        self.client.send(pickle.dumps(f"/join_r {id_r}"))
        self.room_name = self.all_rooms[id_r]
        self.change_state("pr_chat")
        self.client.send(pickle.dumps(f"/get_all_message {id_r}"))
        print(id_r)

    def leave_server(self, ):
        self.client.send(pickle.dumps(f"/leave_r"))
        self.massages.clear()
        self.state = "menu"
        self.draw()
