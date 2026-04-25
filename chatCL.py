import threading

from clientMethod import *

client = socket.create_connection(("localhost", 5555))


root = tk.Tk()
root.geometry(("%dx%d+%d+%d" % (400, 600, 500, 100)))
root.title("ChatClient")

clientMet = ClientMethod(root, client)

def main_loop():
    clientMet.draw()

    root.bind("<Key>", clientMet.key_press)
    root.bind("<MouseWheel>", clientMet.scroll_chat)
    while True:
        try:
            data = client.recv(1024)
            if clientMet.state == "pr_chat":
                clientMet.get_message(pickle.loads(data))
            elif clientMet.state == "join":
                print(pickle.loads(data))
                clientMet.all_rooms = pickle.loads(data)
                clientMet.draw()
        except KeyboardInterrupt:
            break

chat_loop = threading.Thread(target=main_loop)
chat_loop.start()

root.mainloop()
