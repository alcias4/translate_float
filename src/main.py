import flet as ft

from ui import App




def main(page: ft.Page) -> None:
    page.title = "APP"
    page.fonts = {
        "Inter": "src/assets/Inter/Inter-Italic.ttf",
        "Inter_variable": "src/assets/Inter/Inter-Variable.ttf"
    }

    page.theme = ft.Theme(
        font_family="Inter_variable"
    )
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

    page.padding=20
    page.window.frameless = False
    # Native window: transparent
    page.window.bgcolor = ft.Colors.TRANSPARENT

    # Page: 50% transparent
    page.bgcolor = ft.Colors.with_opacity(
        0.9, "#25293B"
    )
    page.scroll = ft.ScrollMode.AUTO
    page.window.width = 500
    page.window.height =  600
    page.render(App)
    page.window.icon = "translator_icon.ico"

if __name__ == "__main__":
    ft.run(main)
