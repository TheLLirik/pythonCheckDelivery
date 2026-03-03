import time

class DemoApp(App):
    def build(self):
        layout = AnchorLayout(
            anchor_x='right',
            anchor_y='bottom'

        )
        button=Button(
            text = 'send',
            size_hint=(.2,.1),
            background_color=('black'),
            color=('black')

        )
        layout.add_widget(button)
        #return layout
        return Float_layot_Demo()
