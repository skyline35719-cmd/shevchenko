answer = "⛅+10°C 🌬️↑4.4m/s"
print(answer)
parts = answer.split()[1]        
print("Вторая часть строки:", parts)

wind = ''                          

for ch in parts:
    if ch.isdigit() or ch == '.':  
        wind += ch                  

print("Скорость ветра:", wind)  

number_wind = float(wind)
if number_wind > 4:
    print("Предупреждение! Штормовой ветер!")
