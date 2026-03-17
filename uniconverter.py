import flet as ft

def main(page: ft.Page):
    # Basic window setup
    page.title = "Universal Unit Converter"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 500
    page.window.height = 650
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 40

    # Everything is relative to 1 Meter (The Base Unit)
    length_rates = {
        "Meters (m)": 1.0,
        "Kilometers (km)": 1000.0,
        "Centimeters (cm)": 0.01,
        "Millimeters (mm)": 0.001,
        "Miles (mi)": 1609.34,
        "Yards (yd)": 0.9144,
        "Feet (ft)": 0.3048,
        "Inches (in)": 0.0254
    }

    # --- UI Elements ---
    title = ft.Text("Length Converter", size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400)
    
    # The large result display
    result_display = ft.Text("0.0000", size=40, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
    result_unit = ft.Text("Meters (m)", size=20, color=ft.Colors.GREY_400)

    # Wrap the result in a nice card
    receipt_card = ft.Card(
        bgcolor=ft.Colors.GREY_900,
        elevation=5,
        content=ft.Container(
            padding=30,
            width=400,
            alignment=ft.Alignment(0, 0),
            content=ft.Column(
                controls=[result_display, result_unit],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0
            )
        )
    )

    # --- The Conversion Engine ---
    def calculate_conversion(e):
        # Check if the input is empty
        if not input_value.value:
            result_display.value = "0"
            result_unit.value = to_dropdown.value or "Feet (ft)"
            page.update()
            return

        try:
            # Get the user's number
            user_input = float(input_value.value.replace(",", "."))
            
            # Get the selected units
            from_unit_name = from_dropdown.value or "Meters (m)"
            to_unit_name = to_dropdown.value or "Feet (ft)"
            
            # Convert input to the Base Unit (Meters)
            value_in_meters = user_input * length_rates[from_unit_name]
            
            # Convert from Base Unit to the Target Unit
            final_result = value_in_meters / length_rates[to_unit_name]
            
            # Update the UI
            result_display.value = f"{final_result:.4f}"
            result_unit.value = to_unit_name
            result_display.color = ft.Colors.CYAN_400 # Flash color on success
            
        except ValueError:
            # If they type letters instead of numbers
            result_display.value = "Error"
            result_display.color = ft.Colors.RED_400
            result_unit.value = "Invalid Number"
            
        page.update()

    # --- Inputs & Dropdowns ---
    dropdown_options = [ft.dropdown.Option(unit) for unit in length_rates.keys()]

    input_value = ft.TextField(
        label="Enter Value",
        value="1",
        text_align=ft.TextAlign.CENTER,
        width=400
    )

    from_dropdown = ft.Dropdown(
        label="From",
        options=dropdown_options,
        value="Meters (m)",
        width=190
    )

    to_dropdown = ft.Dropdown(
        label="To",
        options=dropdown_options,
        value="Feet (ft)",
        width=190
    )

    # Put the dropdowns side by side
    dropdown_row = ft.Row(
        controls=[from_dropdown, ft.Icon(ft.Icons.ARROW_FORWARD, color=ft.Colors.GREY_500), to_dropdown],
        alignment=ft.MainAxisAlignment.CENTER
    )

    convert_btn = ft.ElevatedButton(
        content=ft.Row(
            controls=[
                ft.Icon(ft.Icons.CALCULATE, color=ft.Colors.WHITE),
                ft.Text("Convert Now", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD)
            ],
            tight=True, 
            alignment=ft.MainAxisAlignment.CENTER
        ),
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.CYAN_700
        ),
        on_click=calculate_conversion,
        width=400
    )

    # --- Main Layout Assembly ---
    page.add(
        title,
        ft.Divider(height=20, color="transparent"),
        input_value,
        ft.Divider(height=10, color="transparent"),
        dropdown_row,
        ft.Divider(height=10, color="transparent"),
        convert_btn,
        ft.Divider(height=30, color="transparent"),
        receipt_card
    )

    # Run the calculation once at startup
    calculate_conversion(None)

ft.run(main)