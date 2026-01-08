import flet as ft

def main(page: ft.Page):

    page.title = "Multiusses"
    page.bgcolor = "#1a1a2e"
    page.window.height = 700
    page.window.width = 600
    page.theme_mode = ft.ThemeMode.SYSTEM
    
    

    btn_simple = ft.Button(
        on_click = lambda p:print("Hello word"),
        content = "Basic",
    )

    btn_style = ft.Button(
        content = "Medium",
        bgcolor="#0f3460",
        color="white",
        width=250,
        height=50
    )
    btn_pro = ft.Button(
        
        bgcolor="#0f3460",
        color="white",
        width=250,
        height=50,
        content = ft.Row([

            ft.Icon(ft.Icons.CLOUD_UPLOAD,color='white'),

            ft.Text ( 'select image',color='white', weight = ft.FontWeight.BOLD)
        ])
    )
    page.add(btn_simple)
    page.add(btn_style)
    page.add(btn_pro)



    # page.update()


ft.app(target=main)