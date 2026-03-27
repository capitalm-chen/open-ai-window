#!/usr/bin/env python3
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from openai import OpenAI

client = OpenAI()

class TextOutput(TextInput):
    def insert_text(self, substring, from_undo=False):
        return super().insert_text('', from_undo=from_undo)

class OpenAiLayout(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def send(self, **kwargs):
        input = self.ids['input']
        response = client.responses.create(
            model="gpt-5.4",
            input=input.text,
        )
        self.ids['output'].text = response.output_text
        input.text = ''

class OpenAiApp(App):
    def build(self):
        return OpenAiLayout()

if __name__ == '__main__':
    OpenAiApp().run()
