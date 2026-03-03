
from kivy.app import App
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
import requests



track_code = "LV627753385CN"
class Float_layot_Demo(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.l=Label(
            text="Введите ваш трек-код!",
            size_hint=(1, 0.8),
            pos_hint={"x": 0, 'y': 0.2}
        )
        self.add_widget(self.l)
        self.t = TextInput(
            size_hint = (0.8, 0.05),
            pos_hint = {"x":0, "y": 0}
        )
        self.add_widget(self.t)
        self.btn = Button(
            text = "Send",
            size_hint = (0.2, 0.05),
            pos_hint = {"x":0.8, "y":0}
        )


        def callback(instance, value):
            if value == "down":
                self.remove_widget(self.btn)
                self.remove_widget(self.l)

            else:
                self.add_widget(self.btn)

        self.btn.bind(state=callback)
        self.add_widget(self.btn)
        self.btn.fbind('on_press', lambda x: self.GoogleSearch())
        self.btn.fbind('on_press', lambda x: self.remove_widget(self.btn))
        self.btn.fbind('on_release', lambda x: self.pop())

    def pop(self):
        self.t = TextInput(
            size_hint=(0.8, 0.05),
            pos_hint={"x": 0, "y": 0}
        )
        self.add_widget(self.t)

    def GoogleSearch(self):

        code = self.t.text
        print(code)
        auth = requests.get(
            f'https://api.track24.ru/tracking.json.php?apiKey=af2ba9fbe97492f15cd194c7652e4432&domain=google.com&pretty=true&code={code}')
        auth.encoding = 'utf-8'
        a = auth.json()
        self.l = Label(
            text=(a['data']['lastPoint']['operation']),
            #text = code,
            size_hint=(1, 0.8),
            pos_hint={"x": 0, 'y': 0.2}
        )
        self.add_widget(self.l)
        self.t = TextInput(
            size_hint=(0.8, 0.05),
            pos_hint={"x": 0, "y": 0}
        )



class DemoApp(App):
    def build(self):
        layout = AnchorLayout(
            anchor_x='right',
            anchor_y='bottom'

        )


        return Float_layot_Demo()

demo =DemoApp
demo().run()