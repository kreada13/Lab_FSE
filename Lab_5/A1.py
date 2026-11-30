def short_text(text):
    while ')' in text:
        x1 = text.find(')')
        x0 = text.rfind('(', 0, x1)
        if x0 == -1:
            break
        text = text.replace(text[x0:x1 + 1], '')
    while '  ' in text:
        text = text.replace('  ', ' ')
    text = text.replace(' .', '.')
    return text
text = "Падал (куда он там падал) прошлогодний (значит очень старый) снег (а почему не дождь) () (())."
print("Исходный текст: ", text)
print("Укороченный текст: ", short_text(text))