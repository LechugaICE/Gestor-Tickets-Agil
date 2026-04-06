# Lista global sucia en memoria
tiks = [] 
contador = 1

def guardar_nuevo(prob, prio, coment, fecha):
    global contador
    # No hay validación de si el problema tiene más de 5 palabras
    # Tampoco validamos si la fecha tiene el formato correcto
    tiks.append({
        'id': f'Tik-0{contador}', 
        'p': prob, 
        'pr': prio, 
        'c': coment, 
        'f': fecha, 
        'est': 'Pendiente'
    })
    contador += 1

def obtener_pendientes():
    res = []
    for t in tiks:
        if t['est'] == 'Pendiente':
            res.append(t)
    return res