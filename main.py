import flet as ft
import random
import os

LOGIN_FILE = "login.txt"
CONTACTS_FILE = "contacts.txt"

def load_contacts():
    contacts = [("Waqas", "last seen today at 6:28 PM"), ("Ahmad", "online")]
    try:
        if os.path.exists(CONTACTS_FILE):
            with open(CONTACTS_FILE, "r") as f:
                for line in f:
                    if "|" in line:
                        n, s = line.strip().split("|", 1)
                        contacts.append((n, s))
    except: pass
    return contacts

def is_logged_in():
    try:
        if os.path.exists(LOGIN_FILE):
            with open(LOGIN_FILE, "r") as f:
                return f.read().strip() == "yes"
    except: pass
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
        show_home(0)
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

    def open_call(video):
        room = f"aac-{random.randint(1000,9999)}"
        url = f"https://meet.jit.si/{room}"
        if not video:
            url += "#config.startWithVideoMuted=true"
        page.launch_url(url)

    # --- NAYA CONTACT ADD KARNE WALA ---
    def show_add_contact():
        page.clean()
        new_name = ft.TextField(label="Naam likho - jaise Waqas", width=340, color="black")
        new_num = ft.TextField(label="Number likho", width=340, color="black")
        def save_contact(e):
            if new_name.value.strip() != "":
                try:
                    with open(CONTACTS_FILE, "a") as f:
                        f.write(f"{new_name.value}|{new_num.value}\n")
                except: pass
            show_home(0)
        page.add(ft.Column([
            ft.Text("Naya Contact Add Karo", size=22, weight=ft.FontWeight.BOLD, color="black"),
            ft.Text("Phonebook se naam likho", color="grey"),
            new_name, new_num,
            ft.Button("Save Karo", width=340, on_click=save_contact),
            ft.TextButton("Wapas", on_click=lambda e: show_home(0)),
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER))
        page.update()

    def show_home(tab=0):
        page.clean()
        # UPAR KHALI JAGAH - taaki Header status bar ke neeche aaye
        top_space = ft.Container(height=30, bgcolor="green")
        header = ft.Container(
            content=ft.Row([
                ft.Text("AAC", size=22, weight=ft.FontWeight.BOLD, color="white"),
                ft.Row([
                    ft.IconButton(icon=ft.Icons.PERSON_ADD, icon_color="white", on_click=lambda e: show_add_contact()),
                    ft.TextButton("Logout", on_click=do_logout, style=ft.ButtonStyle(color="white")),
                ], spacing=0),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            bgcolor="green", padding=10,
        )

        contacts = load_contacts()
        if tab == 0:
            body_controls = []
            for n, s in contacts:
                body_controls.append(
                    ft.ListTile(
                        leading=ft.CircleAvatar(content=ft.Text(n[0], color="white"), bgcolor="green"),
                        title=ft.Text(n, color="black", size=18, weight=ft.FontWeight.BOLD),
                        subtitle=ft.Text(s, color="grey"),
                        on_click=lambda e, name=n: show_chat(name),
                    )
                )
            body = ft.Column(body_controls, scroll=ft.ScrollMode.AUTO, expand=True)
        elif tab == 1:
            body = ft.Column([
                ft.Text("Status", size=18, weight=ft.FontWeight.BOLD, color="black"),
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("W", color="white"), bgcolor="green"),
                    title=ft.Text("Waqas", color="black", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("2 min pehle", color="grey")),
            ], expand=True)
        else:
            body = ft.Column([
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("W", color="white"), bgcolor="green"),
                    title=ft.Text("Waqas", color="black", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("Video Call - Aaj", color="grey"),
                    trailing=ft.IconButton(icon=ft.Icons.VIDEOCAM, on_click=lambda e: open_call(True))),
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("A", color="white"), bgcolor="green"),
                    title=ft.Text("Ahmad", color="black", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("Audio Call - Kal", color="grey"),
                    trailing=ft.IconButton(icon=ft.Icons.CALL, on_click=lambda e: open_call(False))),
            ], expand=True)

        # NEECHE WALA - AB BILKUL NEECHE CHIPKEGA
        bottom = ft.Container(
            content=ft.Row([
                ft.TextButton("Chats", on_click=lambda e: show_home(0)),
                ft.TextButton("Status", on_click=lambda e: show_home(1)),
                ft.TextButton("Calls", on_click=lambda e: show_home(2)),
            ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
            bgcolor="#F0F0F0", padding=10,
        )

        page.add(ft.Column([top_space, header, body, bottom], expand=True, spacing=0))
        page.update()

    def show_chat(name):
        page.clean()
        msg_field = ft.TextField(hint_text="Message likho...", expand=True, color="black")
        msgs = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)

        def send_msg(e):
            if msg_field.value.strip() != "":
                msgs.controls.append(ft.Row([ft.Container(content=ft.Text(msg_field.value, color="white"), bgcolor="#005C4B", padding=10, border_radius=10)], alignment=ft.MainAxisAlignment.END))
                msg_field.value = ""
                page.update()

        def send_voice(e):
            # Voice dabane se ab Voice wala dabba aayega
            msgs.controls.append(ft.Row([ft.Container(content=ft.Row([ft.Icon(ft.Icons.MIC, color="white"), ft.Text("Voice Message 0:05", color="white")]), bgcolor="#005C4B", padding=10, border_radius=10)], alignment=ft.MainAxisAlignment.END))
            page.update()
            page.show_snack_bar(ft.SnackBar(ft.Text("Voice Record wala - agle step me asli awaz aayegi")))

        top_space = ft.Container(height=30, bgcolor="green")
        header = ft.Container(
            content=ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color="white", on_click=lambda e: show_home(0)),
                ft.CircleAvatar(content=ft.Text(name[0], color="green"), bgcolor="white", radius=18),
                ft.Text(name, size=18, weight=ft.FontWeight.BOLD, color="white", expand=True),
                ft.IconButton(icon=ft.Icons.VIDEOCAM, icon_color="white", on_click=lambda e: open_call(True)),
                ft.IconButton(icon=ft.Icons.CALL, icon_color="white", on_click=lambda e: open_call(False)),
            ], spacing=0, tight=True),
            bgcolor="green", padding=10,
        )
        bottom = ft.Container(
            content=ft.Row([msg_field, ft.IconButton(icon=ft.Icons.MIC, on_click=send_voice), ft.IconButton(icon=ft.Icons.SEND, icon_color="green", on_click=send_msg)]),
            padding=5, bgcolor="white",
        )
        page.add(ft.Column([top_space, header, msgs, bottom], expand=True, spacing=0))
        page.update()

    if is_logged_in():
        show_home(0)
    else:
        show_login()

if __name__ == "__main__":
    ft.run(main)
