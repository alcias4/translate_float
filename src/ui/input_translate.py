import flet as ft
from collections.abc import Callable


@ft.component
def TranslateField(text: str, set_text: Callable[[str], None], enabled:bool, set_enabled: Callable[[bool], None]) -> ft.Control:

    

    def handle_textfield(e: ft.Event[ft.TextField]):
        text =  e.control.value
        set_text(text)

    text_past = ft.TextField(
        label="text to translate",
        hint_text="Write your text here...",
        value=text,
        multiline=True,
        min_lines=5,
        max_lines=10,
        max_width=500,
        expand=True,
        bgcolor= "#383F56",
        border=ft.OutlineInputBorder(
            border_radius=12,
            side=ft.BorderSide(
                width=1,
                color="#48536D"
            )
        ),
        on_change=handle_textfield,
        read_only=enabled
    )

    cp_read_only = ft.Container(
        border_radius=30,
        bgcolor="#3B4057",
        padding=ft.Padding(12,0,12,0),
        top=-20,
        right=0,
        content=ft.Row(
                tight=True,
                spacing=5,
                controls=[
                    ft.Icon(ft.Icons.LOCK),
                    ft.Text("Read Only"),
                    ft.Switch(
                        value=enabled, 
                        on_change=lambda e: set_enabled(e.control.value)),
                ]
            )
    )

    return ft.Stack(
        expand=True,
        clip_behavior=ft.ClipBehavior.NONE,
        controls=[
            text_past,
            cp_read_only
        ]
    )
