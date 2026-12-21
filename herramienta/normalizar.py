"""MatIA · Funciones para depurar texto y códigos. Retos 2 y 4."""

TILDES = {"Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U", "Ü": "U"}


def normalizar_codigo(texto):
    """' bn022r ' -> 'BN022R' ; '8393184.0' -> '8393184' ; '' -> ''."""

    texto = str(texto).strip().upper()
    if texto.endswith(".0") and texto[:-2].isdigit():
        texto = texto[:-2]
    
    return str(texto)


def normalizar_texto(texto):
    """' Mosquito  curvo ' -> 'MOSQUITO CURVO': mayúsculas, sin tildes, sin espacios sobrantes."""
    # TODO: Reto 2. Recorred las letras de texto.strip().upper() y cambiad las que estén en TILDES.
    # Después, mientras haya '  ' (dos espacios), sustituidlos por uno.
    texto = str(texto).strip().upper()
    for tildada, sin_tilde in TILDES.items():
        texto = texto.replace(tildada, sin_tilde)
    while "  " in texto:
        texto = texto.replace("  ", " ")
    return str(texto)


def es_codigo_fabricante(codigo):
    """True si el código (ya normalizado) tiene la forma habitual: 2 letras, 3 cifras, 1 letra y
    quizá 1 cifra al final. 'BN022R' -> True ; '8393184' -> False ; 'CONMED' -> False."""
    if len(codigo) < 6 or len(codigo) > 7 or not codigo[0:2].isalpha() or not codigo[2:5].isdigit() or not codigo[5].isalpha():
        return False
    if len(codigo) == 7 and not codigo[6].isdigit():
        return False
    return True


def codigo_de_nombre(nombre):
    """'0b181205-NB114R_18_JPG.rf.XYZ' -> 'NB114R'. Formato: hash-CODIGO_indice_...  ('' si no encaja)."""
    # TODO: Reto 4. Mismo código que el martes: split('-', 1) y split('_', 1).
    # Devolved el código ya normalizado con normalizar_codigo.
    if "-" not in nombre:
        return ""
    resto = nombre.split("-", 1)[1]      # lo que va después del primer guion
    if "_" not in resto:
        return ""
    codigo = resto.split("_", 1)[0]      # lo que va antes del primer guion bajo
    return normalizar_codigo(codigo)


def pruebas_reto2():
    assert normalizar_codigo(" bn022r ") == "BN022R"
    assert normalizar_codigo("8393184.0") == "8393184"
    assert normalizar_codigo("") == ""
    assert normalizar_texto(" Mosquito  curvo ") == "MOSQUITO CURVO"
    assert normalizar_texto("Disección") == "DISECCION"
    assert normalizar_texto("") == ""
    assert es_codigo_fabricante("BN022R") and es_codigo_fabricante("EA831R5")
    assert not es_codigo_fabricante("8393184") and not es_codigo_fabricante("CONMED") and not es_codigo_fabricante("")


def pruebas_reto4():
    assert codigo_de_nombre("0b181205-NB114R_18_JPG.rf.XYZ") == "NB114R"
    assert codigo_de_nombre("CAJA_cirugiaGeneralA_s3_01") == ""
    assert codigo_de_nombre("abc-SINGUIONBAJO") == ""
