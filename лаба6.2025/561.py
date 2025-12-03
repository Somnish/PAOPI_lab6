data = input("Input values in form <number>"
" <unit_from> in <unit_to>:  ")

parts = data.split()
value = float(parts[0])
unit_from = parts[1]
unit_to = parts[3]

units = {
    "mile": 1609,
    "yard": 0.9144,
    "foot": 0.3048,
    "inch": 0.0254,
    "km": 1000,
    "m": 1,
    "cm": 0.01,
    "mm": 0.001
}

meters = value * units[unit_from]
result = meters / units[unit_to]

print(f"Result of transforming: {result:.2e}")
