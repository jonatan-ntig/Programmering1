def skapa_lösenord(lösenord):
    assert len(lösenord) >= 8, "Lösenordet måste vara minst 8 tecken långt"
    assert lösenord != "12345678", "Lösenordet får inte vara exakt 12345678"

try:
    skapa_lösenord("12345678")
except AssertionError as e:
    print(e)
