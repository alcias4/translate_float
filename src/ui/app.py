import flet as ft

import pyperclip
from logic import translate_text, txt_voice, handle_sound_sys

from .input_translate import TranslateField
from .menu_voices import VoicesList

@ft.component
def App()-> ft.Control:
    
    text , set_text = ft.use_state("hello") #type: ignore

    text_trn , set_txtTrans =  ft.use_state("hola") #type: ignore

    enabled, set_enabled =  ft.use_state(False) 

    name_voice, set_name_voice =  ft.use_state("Easton")

    async def handle_copy(e: ft.Event[ft.Button]) -> None:
        
        if enabled:
            text_new:str =  pyperclip.paste()
        else:
            text_new = text
        
        set_text(text_new)
        result = "loading..."
        set_txtTrans(result)
        result = await translate_text(text_new)

        set_txtTrans(result)

    async def handle_audio(e: ft.Event[ft.Button]) -> None:
        path =await txt_voice(text=text, voice=name_voice)

        await handle_sound_sys(path=path)
        


    text_translate = ft.TextField(
        label="Translate ES",
        hint_text="Write your text here...",
        multiline=True,
        min_lines=5,
        max_lines=10,
        max_width=500,
        expand=True,
        read_only=True,
        value=text_trn,
        bgcolor= "#383F56",
        border=ft.OutlineInputBorder(
            border_radius=12,
            side=ft.BorderSide(
                width=1,
                color="#48536D"
            )
        )
    )

    btn_trans = ft.Button(
        "translate", 
        min_width=150, 
        expand=4, 
        bgcolor="#8494FF",
        color=ft.Colors.WHITE ,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12),
            elevation={
                ft.ControlState.DEFAULT: 2,
                ft.ControlState.HOVERED: 8,
            },
            shadow_color="#6366F1",
            padding=ft.Padding.symmetric(
                horizontal=10,
                vertical=17
            ),
         
        ),
        
        on_click=handle_copy)

    btn_audio = ft.Button(
        "Audio",
        icon=ft.Icons.VOLUME_UP,
        on_click=handle_audio
    )

    text_past =  TranslateField(
        text=text, 
        set_text=set_text, 
        enabled=enabled, 
        set_enabled=set_enabled
    )

    col_main = ft.Column(
        [
            ft.Text("Translate", size=30),
            text_past,
            VoicesList(name_voice=name_voice, set_name_voice=set_name_voice),
            ft.Row(controls=[btn_audio, btn_trans], max_width=500),
            text_translate
        ], 
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,spacing=20)

    return ft.Container(
        content=col_main,
        padding=0,
        border_radius=10,
    )



