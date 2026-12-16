import flet as ft
import webbrowser
import random
import os

LOGIN_FILE = "login.txt"

def is_logged_in():
    try:
        if os.path.exists(LOGIN_FILE):
            with open(LOGIN_FILE, "r") as f:
                return f.read().strip() == "yes"
    except:
        pass
    return False

def main(page: ft.Page):
    page.title = "AAC"
    page.padding = 0
    page.bgcolor = "white"
    page.theme_mode = ft.ThemeMode.LIGHT

    def do_login(e):
        try:
            with open(LOGIN_FILE, "w") as f: f.write("yes")
        except: pass
        show_home()

    def do_logout(e):
        try:
            if os.path.exists(LOGIN_FILE): os.remove(LOGIN_FILE)
        except: pass
        show_login()

    name_field = ft.TextField(label="Apna Naam", width=340, color="black")
    num_field = ft.TextField(label="Mobile Number", width=340, color="black")

    def show_login():
        page.clean()
        page.add(ft.Column([
            ft.Text("AAC App", size=30, weight=ft.FontWeight.BOLD, color="black"),
            ft.Text("WhatsApp jaisa App", color="black"),
            num_field, name_field,
            ft.Button("Login - Ek baar hi", width=340, on_click=do_login),
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER))
        page.update()

    def bottom_nav(selected):
        return ft.Container(
            content=ft.Row([
                ft.TextButton("💬 Chats", on_click=lambda e: show_home(0)),
                ft.TextButton("🟢 Status", on_click=lambda e: show_home(1)),
                ft.TextButton("📞 Calls", on_click=lambda e: show_home(2)),
            ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
            bgcolor="#F0F0F0", padding=10,
        )

    def show_home(tab=0):
        page.clean()
        header = ft.Container(
            content=ft.Row([
                ft.Text("AAC", size=22, weight=ft.FontWeight.BOLD, color="white"),
                ft.TextButton("Logout", on_click=do_logout, style=ft.ButtonStyle(color="white")),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            bgcolor="green", padding=15,
        )
        if tab == 0:
            body = ft.Column([
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("W", color="white"), bgcolor="green"),
                    title=ft.Text("Waqas", color="black", size=18, weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("last seen today at 6:28 PM", color="grey"),
                    on_click=lambda e: show_chat("Waqas")),
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("A", color="white"), bgcolor="green"),
                    title=ft.Text("Ahmad", color="black", size=18, weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("online", color="green"),
                    on_click=lambda e: show_chat("Ahmad")),
            ])
        elif tab == 1:
            body = ft.Column([
                ft.Text("  Status", size=18, weight=ft.FontWeight.BOLD, color="black"),
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("W", color="white"), bgcolor="green"),
                    title=ft.Text("Waqas", color="black", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("2 min pehle", color="grey")),
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("A", color="white"), bgcolor="green"),
                    title=ft.Text("Ahmad", color="black", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("1 ghanta pehle", color="grey")),
            ])
        else:
            body = ft.Column([
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("W", color="white"), bgcolor="green"),
                    title=ft.Text("Waqas", color="black", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("Video Call - Aaj", color="grey"),
                    trailing=ft.IconButton(icon=ft.Icons.VIDEOCAM, on_click=lambda e: webbrowser.open(f"https://meet.jit.si/aac-{random.randint(1000,9999)}"))),
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("A", color="white"), bgcolor="green"),
                    title=ft.Text("Ahmad", color="black", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("Audio Call - Kal", color="grey"),
                    trailing=ft.IconButton(icon=ft.Icons.CALL, on_click=lambda e: webbrowser.open(f"https://meet.jit.si/aac-{random.randint(1000,9999)}"))),
            ])
        page.add(ft.Column([header, body, bottom_nav(tab)], expand=True))
        page.update()

    # --- YE WALI CHAT THEEK KI HAI ---
    def show_chat(name):
        page.clean()
        msg_field = ft.TextField(hint_text="Message likho...", expand=True, color="black")
        msgs = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)

        def send_msg(e):
            if msg_field.value.strip() != "":
                msgs.controls.append(
                    ft.Row([
                        ft.Container(
                            content=ft.Text(msg_field.value, color="white"),
                            bgcolor="#005C4B", padding=10, border_radius=10,
                        )
                    ], alignment=ft.MainAxisAlignment.END)
                )
                msg_field.value = ""
                page.update()

        def call_video(e):
            webbrowser.open(f"https://meet.jit.si/aac-{random.randint(1000,9999)}")
        def call_audio(e):
            webbrowser.open(f"https://meet.jit.si/aac-{random.randint(1000,9999)}#config.startWithVideoMuted=true")

        # Header - Ab sab kuch screen ke andar hai
        header = ft.Container(
            content=ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color="white", on_click=lambda e: show_home(0)),
                ft.CircleAvatar(content=ft.Text(name[0], color="green"), bgcolor="white", radius=18),
                ft.Text(name, size=18, weight=ft.FontWeight.BOLD, color="white", expand=True),
                ft.IconButton(icon=ft.Icons.VIDEOCAM, icon_color="white", on_click=call_video),
                ft.IconButton(icon=ft.Icons.CALL, icon_color="white", on_click=call_audio),
            ], spacing=0, tight=True),
            bgcolor="green", padding=ft.padding.only(top=35, bottom=8, left=5, right=5),
        )

        # Neeche wala Message box
        bottom = ft.Container(
            content=ft.Row([
                msg_field,
                ft.IconButton(icon=ft.Icons.MIC, on_click=send_msg),
                ft.IconButton(icon=ft.Icons.SEND, icon_color="green", on_click=send_msg),
            ]),
            padding=5, bgcolor="white",
        )

        page.add(
            ft.Column([
                header,
                msgs,
                bottom,
            ], expand=True, spacing=0)
        )
        page.update()

    if is_logged_in():
        show_home(0)
    else:
        show_login()

if __name__ == "__main__":
    ft.run(main)
