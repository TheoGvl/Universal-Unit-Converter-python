# Universal Unit Converter

A sleek, robust desktop application built with Python and the Flet framework. This Universal Unit Converter allows users to easily convert between various units of length (Meters, Kilometers, Miles, Feet, etc.) using an intuitive dropdown interface and a clean, modern Dark Mode UI.

## Key Features
* **Base-Unit Conversion Engine:** Instead of hardcoding hundreds of conversion combinations, the application uses a smart dictionary-based engine. It converts the input to a common base unit and then to the target unit, ensuring mathematical accuracy and highly readable code.
* **Dynamic Dropdowns:** The dropdown options are generated dynamically from the dictionary keys using Python list comprehensions, making it incredibly easy to add new units in the future.
* **Strict Type Safety:** The codebase is fully optimized to satisfy strict type-checking tools like Pylance, utilizing explicit string fallbacks (`str | None` handling) to prevent runtime crashes.
* **Graceful Error Handling:** Includes `try...except` blocks that catch invalid user inputs such as typing letters instead of numbers and provide immediate visual feedback without breaking the application.

## Technologies & Skills Demonstrated
* **Python & Flet Framework:** Designing responsive desktop graphical user interfaces.
* **Data Structures:** Utilizing Python Dictionaries (`dict`) for efficient data mapping and retrieval.
* **UI/UX Design:** Implementing modern layout concepts, including centered coordinate alignments (`ft.Alignment`), floating cards with shadows (`ft.Card`), and color-coded status updates.
* **Type Hinting & Safety:** Writing robust code that adheres to strict static type checking standards.

## How to Run
Ensure the Flet library is installed on your machine:
   pip install flet
