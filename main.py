import flet as ft
import random
import json

PHONEBOOK_TEST = [
    ("Waqas", "last seen today at 6:28 PM"),
    ("Ahmad", "online"),
    ("Ali", "last seen 2 min ago"),
    ("Bilal", "online"),
    ("Usman", "last seen yesterday"),
    ("Hamza", "online"),
]

ALL_MSGS = {}
ALL_CONTACTS = [("Waqas", "last seen today at 6:28 PM"), ("Ahmad", "online")]

async def main(page: ft.Page):
    page.title = "AAC"
    page.padding = 0
    page.bgcolor = "white"
    page.theme_mode = ft.ThemeMode.LIGHT

    # Browser ki yaad se purane message lao
    try:
        saved = await page.client_storage.get("aac_msgs")
        if saved:
            ALL_MSGS.update(json.loads(saved))
    except: pass
    try:
        saved_c = await page.client_storage.get("aac_contacts")
        if saved_c:
            data_c = json.loads(saved_c)
            ALL_CONTACTS.clear()
            for n, s in data_c:
                ALL_CONTACTS.append((n, s))
    except: pass

    async def save_all():
        try:
            await page.client_storage.set("aac_msgs", json.dumps(ALL_MSGS))
            await page.client_storage.set("aac_contacts", json.dumps(ALL_CONTACTS))
        except: pass

    # --- BROWSER VOICE RECORDER ---
    audio_rec = ft.AudioRecorder()
    page.overlay.append(audio_rec)
    is_recording = {"on": False}

    def do_login(e):
        show_home(0)
    def do_logout(e):
        show_login()

    name_field = ft.TextField(label="Apna Naam", width=340, color="black")
    num_field = ft.TextField(label="Mobile Number", width=340, color="black")

    def show_login():
        page.clean()
        page.add(ft.Column([
            ft.Container(height=40),
            ft.Text("AAC App", size=30, weight=ft.FontWeight.BOLD, color="black"),
            ft.Text("WhatsApp jaisa App - Browser Version", color="black"),
            num_field, name_field,
            ft.Button("Login - Ek baar hi", width=340, on_click=do_login),
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER))
        page.update()

    # --- CALL - BROWSER ME HI KHULEGI, CAMERA / MIC MANGEGI ---
    def open_call(video):
        room = f"aac-{random.randint(1000,9999)}"
        # Jitsi Browser me khulta hai, wahi Camera / Mic mangta hai
        url = f"https://meet.jit.si/{room}"
        if not video:
            url += "#config.startWithVideoMuted=true&config.startWithAudioMuted=false"
        else:
            url += "#config.startWithVideoMuted=false"
        # Browser me naya tab me kholo
        page.open_url(url)

    def sync_phonebook(e):
        ALL_CONTACTS.clear()
        for n, s in PHONEBOOK_TEST:
            ALL_CONTACTS.append((n, s))
        page.run_task(save_all)
        show_home(0)

    def show_add_contact():
        page.clean()
        new_name = ft.TextField(label="Naam likho", width=340, color="black")
        new_num = ft.TextField(label="Number likho", width=340, color="black")
        def save_contact(e):
            if new_name.value.strip() != "":
                ALL_CONTACTS.append((new_name.value, "online"))
                page.run_task(save_all)
            show_home(0)
        page.add(ft.Column([
            ft.Container(height=40),
            ft.Text("Naya Contact Add Karo", size=22, weight=ft.FontWeight.BOLD, color="black"),
            new_name, new_num,
            ft.Button("Save Karo", width=340, on_click=save_contact),
            ft.Button("Phonebook Sync (Test)", width=340, on_click=sync_phonebook),
            ft.TextButton("Wapas", on_click=lambda e: show_home(0)),
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER))
        page.update()

    def show_home(tab=0):
        page.clean()
        top_space = ft.Container(height=30, bgcolor="green")
        header = ft.Container(
            content=ft.Row([
                ft.Text("AAC", size=22, weight=ft.FontWeight.BOLD, color="white"),
                ft.Row([
                    ft.IconButton(icon=ft.Icons.SYNC, icon_color="white", on_click=sync_phonebook),
                    ft.IconButton(icon=ft.Icons.PERSON_ADD, icon_color="white", on_click=lambda e: show_add_contact()),
                    ft.TextButton("Logout", on_click=do_logout, style=ft.ButtonStyle(color="white")),
                ], spacing=0),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            bgcolor="green", padding=10,
        )
        if tab == 0:
            body_controls = []
            for n, s in ALL_CONTACTS:
                last = ""
                if n in ALL_MSGS and ALL_MSGS[n]:
                    last = ALL_MSGS[n][-1][1][:30]
                body_controls.append(
                    ft.ListTile(
                        leading=ft.CircleAvatar(content=ft.Text(n[0], color="white"), bgcolor="green"),
                        title=ft.Text(n, color="black", size=18, weight=ft.FontWeight.BOLD),
                        subtitle=ft.Text(last if last else s, color="grey"),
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
                    subtitle=ft.Text("Video Call - Aaj - Browser me khulegi", color="grey"),
                    trailing=ft.IconButton(icon=ft.Icons.VIDEOCAM, on_click=lambda e: open_call(True))),
                ft.ListTile(leading=ft.CircleAvatar(content=ft.Text("A", color="white"), bgcolor="green"),
                    title=ft.Text("Ahmad", color="black", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text("Audio Call - Kal - Browser me khulegi", color="grey"),
                    trailing=ft.IconButton(icon=ft.Icons.CALL, on_click=lambda e: open_call(False))),
            ], expand=True)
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
        msg_field = ft.TextField(hint_text="Message likho... ya Mic dabake bolo", expand=True, color="black")
        status_txt = ft.Text("", color="red", size=12)
        msgs = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)
        if name not in ALL_MSGS:
            ALL_MSGS[name] = []
        for typ, txt in ALL_MSGS[name]:
            if typ == "voice":
                msgs.controls.append(ft.Row([ft.Container(content=ft.Row([ft.Icon(ft.Icons.MIC, color="white"), ft.Text(txt, color="white")], spacing=5), bgcolor="#005C4B", padding=10, border_radius=10)], alignment=ft.MainAxisAlignment.END))
            else:
                msgs.controls.append(ft.Row([ft.Container(content=ft.Text(txt, color="white"), bgcolor="#005C4B", padding=10, border_radius=10)], alignment=ft.MainAxisAlignment.END))
        def send_msg(e):
            if msg_field.value.strip() != "":
                txt = msg_field.value
                ALL_MSGS[name].append(["text", txt])
                page.run_task(save_all)
                msgs.controls.append(ft.Row([ft.Container(content=ft.Text(txt, color="white"), bgcolor="#005C4B", padding=10, border_radius=10)], alignment=ft.MainAxisAlignment.END))
                msg_field.value = ""
                page.update()

        # --- VOICE MESSAGE - BROWSER MIC SE ---
        async def toggle_voice(e):
            # Pehli baar daba -> Recording shuru, Browser Mic mangega
            # Doosri baar daba -> Recording band, Voice Message ban jayega
            if not is_recording["on"]:
                is_recording["on"] = True
                status_txt.value = "🔴 Recording... Bolo, phir dobara Mic dabao band karne ke liye"
                page.update()
                try:
                    await audio_rec.start()
                except Exception as ex:
                    status_txt.value = f"Mic nahi khula: {ex} - Browser ko Mic Permission Allow karo"
                    is_recording["on"] = False
                    page.update()
            else:
                is_recording["on"] = False
                try:
                    await audio_rec.stop()
                except: pass
                ALL_MSGS[name].append(["voice", "Voice Message - Browser se Record hua"])
                page.run_task(save_all)
                msgs.controls.append(ft.Row([ft.Container(content=ft.Row([ft.Icon(ft.Icons.MIC, color="white"), ft.Text("Voice Message - Browser se Record hua", color="white")], spacing=5), bgcolor="#005C4B", padding=10, border_radius=10)], alignment=ft.MainAxisAlignment.END))
                status_txt.value = "Voice Message bhej diya ✅"
                page.update()

        # --- BOLO TO TYPE HO - BROWSER SPEECH ---
        def voice_to_text(e):
            # Browser ka SpeechRecognition chalao, jo bologe wo TextField me aa jayega
            page.run_javascript("""
                try {
                    var rec = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
                    rec.lang = 'ur-PK';
                    rec.onresult = function(event) {
                        var txt = event.results[0][0].transcript;
                        // Flet ko wapas bhejo - clipboard me daal do, wahan se copy karke paste kar lo
                        navigator.clipboard.writeText(txt);
                        alert('Tumne bola: ' + txt + ' - Ye Copy ho gaya, Message wali jagah me Paste kar do');
                    };
                    rec.start();
                } catch(err) {
                    alert('Speech nahi chala: ' + err + ' - Chrome me kholo');
                }
            """)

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
            content=ft.Column([
                status_txt,
                ft.Row([
                    msg_field,
                    ft.IconButton(icon=ft.Icons.KEYBOARD_VOICE, tooltip="Bolo to Type hoga", on_click=voice_to_text),
                    ft.IconButton(icon=ft.Icons.MIC, tooltip="Voice Record karo", on_click=toggle_voice),
                    ft.IconButton(icon=ft.Icons.SEND, icon_color="green", on_click=send_msg)
                ]),
            ]),
            padding=5, bgcolor="white",
        )
        page.add(ft.Column([top_space, header, msgs, bottom], expand=True, spacing=0))
        page.update()

    show_login()

if __name__ == "__main__":
    ft.run(main)
