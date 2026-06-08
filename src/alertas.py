def avaliar(dados):
    alertas = []

    if dados["temperatura"] > 70:
        alertas.append("Temperatura crítica")

    if dados["energia"] < 20:
        alertas.append("Energia crítica")

    if dados["latencia"] > 250:
        alertas.append("Latência elevada")

    return alertas