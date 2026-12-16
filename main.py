from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.screenmanager import ScreenManager, Screen

class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main = BoxLayout(orientation='vertical')
        top = BoxLayout(orientation='horizontal', size_hint=(1, 0.14), padding=8, spacing=8)
        logo = Button(text='Aac', font_size=26, bold=True, color=(0,0,0,1), background_normal='',
