from src.engine import MissionEngine

engine = MissionEngine()

while True:

    pergunta = input("\nPergunta: ")

    if pergunta.lower() == "sair":
        break

    print(engine.analyze(pergunta))