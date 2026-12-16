import flet as ft
import webbrowser
import random
import time

# Ek contact ka data - Waqas jaisa
contacts = [
    {"name": "Waqas", "num": "03001234567", "last": "last seen today at 6:28 PM", "msgs": [
        ("video", "Video - 0:03 - 4:00 PM"),
        ("voice_in", "Voice - 0:06 - 4:00 PM"),
        ("voice_out", "Voice - 0:06 - 4:00 PM ✓✓"),
        ("text", "Sweatcoin: Healthier planet... - 5:40 PM"),
    ]},
    {"name": "Ahmad", "num": "03007654321", "last": "online", "msgs": [("text", "Salam bhai")]},
]
my_name = "Arslan"

def main(page: ft.Page):
    page.title = "AAC WhatsApp"
    page.window_width = 400
    page.window_height = 700
    page.padding = 0
    page.bgcolor = "#0B141A"

    def open_jitsi(video_on, name):
        room = f"aac-{random.randint(1000,9999)}"
        link = f"https://meet.jit.si/{room}"
        if not video_on:
            link += "#config.startWithVideoMuted=true"
        # Browser me Allow Camera dabana zaroori hai
        webbrowser.open(link)

    def show_login():
        page.clean()
        page.add(ft.Column([
            ft.Text("AAC App", size=30, weight=ft.FontWeight.BOLD, color="white"),
            ft.TextField(label="Mobile Number", width=340),
            ft.TextField(label="Apna Naam", width=340),
            ft.Button("Login", width=340, on_click=lambda e: show_contacts()),
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER))
        page.update()

    def show_contacts():
        page.clean()
        col = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)
        col.controls.append(ft.Container(content=ft.Text("Chats", size=22, weight=ft.FontWeight.BOLD, color="white"), bgcolor="#0B141A", padding=15))
        for c in contacts:
            col.controls.append(ft.Container(
                content=ft.Row([
                    ft.CircleAvatar(content=ft.Text(c["name"][0]), bgcolor="#00A884", radius=24),
                    ft.Column([ft.Text(c["name"], size=17, weight=ft.FontWeight.BOLD, color="white"), ft.Text(c["last"], size=12, color="grey")], expand=True),
                ]),
                padding=10, on_click=lambda e, contact=c: show_chat(contact), ink=True,
            ))
        page.add(col)
        page.update()

    def show_chat(contact):
        page.clean()
        # UPAR - Bilkul WhatsApp jaisa - Back + Photo + Naam + Last Seen + Video + Call
        header = ft.Container(
            content=ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color="white", on_click=lambda e: show_contacts()),
                ft.CircleAvatar(content=ft.Text(contact["name"][0]), bgcolor="#00A884", radius=20),
                ft.Column([
                    ft.Text(contact["name"], size=18, weight=ft.FontWeight.BOLD, color="white"),
                    ft.Text(contact["last"], size=12, color="#AEBAC1"),
                ], expand=True, spacing=0),
                ft.IconButton(icon=ft.Icons.VIDEOCAM, icon_color="white", on_click=lambda e: open_jitsi(True, contact["name"])),
                ft.IconButton(icon=ft.Icons.CALL, icon_color="white", on_click=lambda e: open_jitsi(False, contact["name"])),
            ]),
            bgcolor="#202C33", padding=5,
        )

        # BEECH - Messages - Video, Voice, Text
        msgs_col = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)
        for typ, txt in contact["msgs"]:
            if typ == "video":
                # Video wala bubble - left side
                msgs_col.controls.append(ft.Container(
                    content=ft.Column([ft.Text("▶ Video - 0:03", size=16, color="white"), ft.Text(txt, size=11, color="white")]),
                    bgcolor="#202C33", padding=10, border_radius=12, margin=ft.margin.only(left=10, right=80, top=5), alignment=ft.alignment.center_left,
                ))
            elif typ == "voice_in":
                msgs_col.controls.append(ft.Container(
                    content=ft.Row([ft.Text("▶", size=20, color="white"), ft.Text("▬▬▬▬▬▬  0:06", color="white"), ft.Text("🎤", size=18)]),
                    bgcolor="#202C33", padding=10, border_radius=15, margin=ft.margin.only(left=10, right=60, top=5),
                ))
            elif typ == "voice_out":
                msgs_col.controls.append(ft.Container(
                    content=ft.Row([ft.Text("▶", size=20, color="white"), ft.Text("▬▬▬▬▬▬  0:06  ✓✓", color="white")]),
                    bgcolor="#005C4B", padding=10, border_radius=15, margin=ft.margin.only(left=80, right=10, top=5),
                ))
            else:
                msgs_col.controls.append(ft.Container(
                    content=ft.Text(txt, color="white"), bgcolor="#202C33", padding=10, border_radius=12, margin=ft.margin.only(left=10, right=60, top=5),
                ))

        # NEECHE - Message + Attach + Camera + Mic - Bilkul WhatsApp jaisa
        msg_field = ft.TextField(hint_text="Message", expand=True, bgcolor="#202C33", color="white", border_radius=25)
        def send_msg(e):
            if msg_field.value:
                contact["msgs"].append(("text", msg_field.value))
                msg_field.value = ""
                show_chat(contact)
        def voice_msg(e):
            contact["msgs"].append(("voice_out", "Voice - 0:06"))
            show_chat(contact)

        bottom = ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Row([
                        ft.Text("😊", size=22),
                        msg_field,
                        ft.Text("📎", size=20),
                        ft.Text("📷", size=20),
                    ], spacing=8),
                    bgcolor="#202C33", border_radius=25, padding=8, expand=True,
                ),
                ft.CircleAvatar(content=ft.Text("🎤", size=20), bgcolor="#00A884", radius=24, on_click=voice_msg),
            ], spacing=8),
            padding=8, bgcolor="#0B141A",
        )
        # Send ke liye Enter dabao ya field ke saath
        msg_field.on_submit = send_msg

        page.add(ft.Column([header, msgs_col, bottom], expand=True, spacing=0))
        page.update()

    show_login()

if __name__ == "__main__":
    ft.run(main)
