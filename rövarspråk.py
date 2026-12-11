import re
konsonanter=r'([bcdfghjklmnpqrstvwxz])'
rövarspråk=r'([bcdfghjklmnpqrstvwxz])o\1'

def sv_to_rövarspråk(string: str):
    return re.sub(konsonanter, lambda m: m.group(0) + 'o' + m.group(0).lower(), string, flags=re.IGNORECASE)

def rövarspråk_to_sv(string: str):
    return re.sub(rövarspråk, r'\1', string, flags=re.IGNORECASE)

def översätt(string: str):
    if re.fullmatch(r'(?:([bcdfghjklmnpqrstvwxz])o\1|[aouåeiyäö]|[^a-zåäö])*', string, flags=re.IGNORECASE):
        return rövarspråk_to_sv(string)
    else:
        return sv_to_rövarspråk(string)

print(översätt(input("Skriv in texten du vill översätta: ")))