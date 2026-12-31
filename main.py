import flet as ft

def main(page: ft.Page):
    page.title = "Tip Around the World"

    page.add(
        ft.Text(
            "🌍 Tip Around the World",
            size=30,
            weight=ft.FontWeight.BOLD
        )
    )

ft.run(main)