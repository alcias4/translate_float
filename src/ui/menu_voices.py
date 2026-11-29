import flet as ft
from collections.abc import Callable


VOICES_FEM_US = ["Zoey", "Juniper", "Everly", "Harper", "Hadley", "Delia"]

VOICES_MALE_US = ["Easton", "Micah", "Trevor", "Russell", "Preston", "Miles"]

VOICES_FEM_UK: list[str] = [
    "Maeve",
    "Freya",
    "Pippa",
    "Elodie-Rose",
    "Imogen",
    "Lottie",
    "Bryony",
]

VOICES_MALE_UK: list[str] = [
    "Alfie",
    "Hugh",
    "Edwin",
    "Spencer",
    "Toby",
    "Teddy",
]

VOICES_CHARACTERS: list[str] = [
    "Captain Silas Blackwater",
    "Morwenna of the Deep",
    "Old Mortlake",
    "Azgorath",
    "Fennick the Young Elf",
    "The Thing Under the Stairs",
    "Vyrmathrax the Ancient",
    "Grub the Ogre",
    "Master Aldric",
    "The Snow Queen",
    "Sir Bramwell",
    "Fairy Godmother",
]




@ft.component
def VoicesList(name_voice:str,set_name_voice:Callable[[str], None] ) -> ft.Control:

    voices, set_voices =  ft.use_state("EU")
    list_v, set_list_v = ft.use_state(VOICES_MALE_US)

    list_type_voices  = ["EU", "UK", "CHARACTER"]


    def handle_voices(lang:str):
        set_voices(lang)
        v = lang

        if v == "EU":
            set_list_v(VOICES_MALE_US)
            set_name_voice(VOICES_MALE_US[0])

        if v == "UK":
            set_list_v(VOICES_MALE_UK)
            set_name_voice(VOICES_MALE_UK[0])

        if v == "CHARACTER":
            set_list_v(VOICES_CHARACTERS)
            set_name_voice(VOICES_CHARACTERS[0])




    select_list_voices =  ft.Dropdown(
        expand=True,
        value=name_voice,
        options=[
            ft.DropdownOption(key=voice, text=voice)
            for voice in list_v 
        ],
        on_select=lambda e: set_name_voice(e.control.value or "")
    )


    btn_list = [
        ft.Button(        
            content=lang,
            on_click=lambda e, lang=lang: handle_voices(lang=lang),
            bgcolor="#2563EB" if lang == voices else "#252937",
            style=ft.ButtonStyle(
            bgcolor={
                ft.ControlState.HOVERED: "#414B60",
                ft.ControlState.PRESSED: "#2563EB",
                ft.ControlState.DEFAULT: "#252937",
            },
            color="#FFFFFF",
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
        ) for lang in list_type_voices]

    
    menu_voices = ft.Container(
        expand=True,
        content=ft.Row(
                alignment=ft.MainAxisAlignment.START,
                controls=btn_list # type: ignore
            )   
    )



    return ft.Container(
        max_width=500,
        content=ft.Column(
            controls=[
                menu_voices,
                select_list_voices
            ]
        )
    )




