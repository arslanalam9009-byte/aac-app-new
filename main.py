import flet as ft
import webbrowser
import random
import time

contacts = [
    {"name": "Ahmad", "num": "03001234567"},
    {"name": "Ali", "num": "03007654321"},
]
call_history = []
my_name = "Arslan"
my_num = ""

def main(page: ft.Page):
    page.title = "AAC WhatsApp - Jaisa App"
    page.window_width = 400
    page.window_height = 700
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def open_jitsi(video_on):
        room = f"aac-room-{random.randint(1000,9999)}"
        link = f"https://meet.jit.si/{room}"
        if not video_on:
            link += "#config.startWithVideoMuted=true"
        call_history.append(f"{'Video' if video_on else 'Audio'} Call - Room {room} - {time.strftime('%H:%M')}")
        try:
            webbrowser.open(link)
        except:
            pass
        show_calls()
        page.update()

    def make_call(num, video_on):
        open_jitsi(video_on)

    # --- LOGIN ---
    def show_login():
        page.clean()
        page.add(ft.Text("AAC App", size=28, weight=ft.FontWeight.BOLD))
        page.add(ft.Text("Apna Number Daal Ke Login Karo", size=16))
        num_field = ft.TextField(label="Mobile Number", hint_text="0300xxxxxxx")
        name_field = ft.TextField(label="Apna Naam", hint_text="Arslan")
        def do_login(e):
            global my_name, my_num
            if num_field.value and name_field.value:
                my_name = name_field.value
                my_num = num_field.value
                show_otp()
        page.add(num_field)
        page.add(name_field)
        page.add(ft.Button("Login", on_click=do_login))
        page.update()

    def show_otp():
        page.clean()
        page.add(ft.Text("OTP Daalo", size=24, weight=ft.FontWeight.BOLD))
        page.add(ft.Text("Demo OTP hai: 1234", size=14))
        otp_field = ft.TextField(label="OTP", hint_text="1234")
        def check_otp(e):
            if otp_field.value == "1234":
                show_home()
            else:
                page.add(ft.Text("Galat OTP! 1234 likho", color="red"))
                page.update()
        page.add(otp_field)
        page.add(ft.Button("Verify", on_click=check_otp))
        page.add(ft.Button("Back", on_click=lambda e: show_login()))
        page.update()

    # --- BOTTOM NAV ---
    def bottom_nav():
        return ft.Row([
            ft.Button("Chats", on_click=lambda e: show_home()),
            ft.Button("Status", on_click=lambda e: show_status()),
            ft.Button("Community", on_click=lambda e: show_community()),
            ft.Button("Calls", on_click=lambda e: show_calls()),
        ])

    # --- HOME / CHATS / CONTACTS ---
    def show_home():
        page.clean()
        page.add(ft.Text(f"Salam {my_name} - {my_num}", size=18, weight=ft.FontWeight.BOLD))
        page.add(ft.Text("Contacts List - Neeche Se Contact Chuno", size=14))
        for c in contacts:
            page.add(ft.Row([
                ft.Text(f"{c['name']} - {c['num']}"),
                ft.Button("Audio", on_click=lambda e, n=c['num']: make_call(n, False)),
                ft.Button("Video", on_click=lambda e, n=c['num']: make_call(n, True)),
            ]))
        page.add(ft.Text("--- Naya Contact Add Karo ---", size=14))
        n_name = ft.TextField(label="Naam")
        n_num = ft.TextField(label="Number")
        def add_contact(e):
            if n_name.value and n_num.value:
                contacts.append({"name": n_name.value, "num": n_num.value})
                show_home()
        page.add(n_name)
        page.add(n_num)
        page.add(ft.Button("+ Add Contact", on_click=add_contact))
        page.add(ft.Text("--- Group Call - 1 Link Se 6 Log ---", size=14))
        page.add(ft.Button("Group Video Call", on_click=lambda e: open_jitsi(True)))
        page.add(ft.Button("Group Audio Call", on_click=lambda e: open_jitsi(False)))
        page.add(bottom_nav())
        page.update()

    def show_status():
        page.clean()
        page.add(ft.Text("Status", size=24, weight=ft.FontWeight.BOLD))
        page.add(ft.Text("Mera Status: Salam! Main AAC App use kar raha hun"))
        page.add(ft.TextField(label="Naya Status Likho"))
        page.add(ft.Button("Status Lagao", on_click=lambda e: show_status()))
        page.add(bottom_nav())
        page.update()

    def show_community():
        page.clean()
        page.add(ft.Text("Community", size=24, weight=ft.FontWeight.BOLD))
        page.add(ft.Text("AAC Community - Sab Log Yahan Hain"))
        page.add(ft.Text("Group 1: Family Group"))
        page.add(ft.Text("Group 2: Dost Group"))
        page.add(ft.Button("Nayi Community Banao", on_click=lambda e: show_community()))
        page.add(bottom_nav())
        page.update()

    def show_calls():
        page.clean()
        page.add(ft.Text("Calls - Call History", size=24, weight=ft.FontWeight.BOLD))
        if len(call_history) == 0:
            page.add(ft.Text("Abhi koi call nahi hai"))
        else:
            for h in call_history:
                page.add(ft.Text(h))
        page.add(ft.Text("--- Jaldi Call Karo ---", size=14))
        page.add(ft.Button("Nayi Audio Call", on_click=lambda e: open_jitsi(False)))
        page.add(ft.Button("Nayi Video Call", on_click=lambda e: open_jitsi(True)))
        page.add(bottom_nav())
        page.update()

    show_login()

if __name__ == "__main__":
    ft.run(main)
