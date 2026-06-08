from src.telemetria import coletar
from src.alertas import avaliar

class MissionEngine:

    def analyze(self, pergunta):

        dados = coletar()

        alertas = avaliar(dados)

        resposta = "\n=== CONNECTSAT ===\n\n"

        resposta += f"Temperatura: {dados['temperatura']}°C\n"
        resposta += f"Energia: {dados['energia']}%\n"
        resposta += f"Latência: {dados['latencia']}ms\n\n"

        if alertas:
            resposta += "ALERTAS:\n"

            for alerta in alertas:
                resposta += f"- {alerta}\n"

        else:
            resposta += "Nenhum alerta encontrado.\n"

        return resposta