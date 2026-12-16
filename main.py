import flet as ft

def main(page: ft.Page):
    page.title = "AAC App"
    page.bgcolor = "#075E54"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def open_chat(e):
        page.clean()
        page.add(ft.Text("CHAT", size=30, color="white", weight="bold"))
        page.add(ft.TextField(hint_text="Message likho...", width=300))
        page.add(ft.ElevatedButton("Send", bgcolor="white", color="black"))
        page.add(ft.ElevatedButton("Back", on_click=lambda _: main(page)))

    def open_call(e):
        page.clean()
        page.add(ft.Text("CALL", size=30, color="white", weight="bold"))
        page.add(ft.Text("Calling...", size=20, color="white"))
        page.add(ft.ElevatedButton("Back", on_click=lambda _: main(page)))

    def open_status(e):
        page.clean()
        page.add(ft.Text("STATUS", size=30, color="white", weight="bold"))
        page.add(ft.Text("No status yet", size=20, color="white"))
        page.add(ft.ElevatedButton("Back", on_click=lambda _: main(page)))

    page.add(
        ft.Text("AAC", size=40, color="white", weight="bold"),
        ft.Text("WhatsApp jaisa App", size=16, color="white"),
        ft.ElevatedButton("CALL", width=300, height=60, on_click=open_call),
        ft.ElevatedButton("CHAT", width=300, height=60, on_click=open_chat),
        ft.ElevatedButton("STATUS", width=300, height=60, on_click=open_status),
    )

ft.app(main)
