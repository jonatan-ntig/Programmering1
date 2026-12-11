def registrera_användare(användarnamn, ålder: int):
    if not isinstance(ålder, int):
        raise TypeError("Ålder måste vara ett heltal")
    if användarnamn == "":
        raise ValueError("Användarnamnet får inte vara tomt")
    if ålder < 13:
        raise ValueError("Användaren är för ung")
    
try:
    registrera_användare("", 18)
except Exception as e:
    print(e)

try:
    registrera_användare("Test", 12)
except Exception as e:
    print(e)


try:
    registrera_användare("Test", "18")
except Exception as e:
    print(e)