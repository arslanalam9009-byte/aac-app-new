import flet as ft
import webbrowser
import random
import os

# Login yaad rakhne ke liye ek choti file
LOGIN_FILE = "login.txt"

def is_logged_in():
    try:
        if os.path.exists(LOGIN_FILE):
            with open(LOGIN_FILE, "r") as f:
                if f.read().strip() == "yes":
                    return True
    except:
        pass
    return False

def main(page: ft.Page):
    page.title = "AAC"
    page.padding = 0
    page.bgcolor = "white"

    def do_login(e):
        # File me YES likh diya - ab dobara login nahi mangega
        try:
            with open(LOGIN_FILE, "w") as f:
                f.write("yes")
        except:
            pass
        show_chats()

    def do_logout(e):
        try:
            if os.path.exists(LOGIN_FILE):
                os.remove(LOGIN_FILE)
        except:
            pass
        show_login()

    name_field = ft.TextField(label="Apna Naam", width=340)
    num_field = ft.TextField(label="Mobile Number", width=340)

    def show_login():
        page.clean()
        page.add(
            ft.Column([
                ft.Text("AAC App", size=30, weight=ft.FontWeight.BOLD),
                ft.Text("WhatsApp jaisa App"),
                num_field,
                name_field,
                ft.Button("Login - Ek baar hi", width=340, on_click=do_login),
            ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )
        page.update()

    def show_chats():
        page.clean()
        page.add(
            ft.Column([
                ft.Container(
                    content=ft.Row([
                        ft.Text("Chats", size=22, weight=ft.FontWeight.BOLD, color="white", expand=True),
                        ft.TextButton("Logout", on_click=do_logout),
                    ]),
                    bgcolor="green", padding=15, width=400,
                ),
                ft.ListTile(
                    leading=ft.CircleAvatar(content=ft.Text("W"), bgcolor="green"),
                    title=ft.Text("Waqas"),
                    subtitle=ft.Text("last seen today at 6:28 PM"),
                    on_click=lambda e: show_chat("Waqas"),
                ),
                ft.ListTile(
                    leading=ft.CircleAvatar(content=ft.Text("A"), bgcolor="green"),
                    title=ft.Text("Ahmad"),
                    subtitle=ft.Text("online"),
                    on_click=lambda e: show_chat("Ahmad"),
                ),
            ])
        )
        page.update()

    def show_chat(name):
        page.clean()
        msg_field = ft.TextField(hint_text="Message", expand=True)
        msgs = ft.Column()

        def send_msg(e):
            if msg_field.value:
                msgs.controls.append(
                    ft.Container(
                        content=ft.Text(msg_field.value, color="white"),
                        bgcolor="#005C4B", padding=10, border_radius=10,
                    )
                )
                msg_field.value = ""
                page.update()

        def call_video(e):
            room = f"aac-{random.randint(1000,9999)}"
            webbrowser.open(f"https://meet.jit.si/{room}")

        def call_audio(e):
            room = f"aac-{random.randint(1000,9999)}"
            webbrowser.open(f"https://meet.jit.si/{room}#config.startWithVideoMuted=true")

        page.add(
            ft.Column([
                ft.Container(
                    content=ft.Row([
                        ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color="white", on_click=lambda e: show_chats()),
                        ft.CircleAvatar(content=ft.Text(name[0]), bgcolor="white"),
                        ft.Text(name, size=18, weight=ft.FontWeight.BOLD, color="white", expand=True),
                        ft.IconButton(icon=ft.Icons.VIDEOCAM, icon_color="white", on_click=call_video),
                        ft.IconButton(icon=ft.Icons.CALL, icon_color="white", on_click=call_audio),
                    ]),
                    bgcolor="green", padding=5,
                ),
                msgs,
                ft.Row([
                    msg_field,
                    ft.IconButton(icon=ft.Icons.MIC, on_click=send_msg),
                    ft.IconButton(icon=ft.Icons.SEND, on_click=send_msg),
                ]),
            ], expand=True)
        )
        page.update()

    # App khulte hi check - file me YES hai to seedha Chats
    if is_logged_in():
        show_chats()
    else:
        show_login()

if __name__ == "__main__":
    ft.run(main)
