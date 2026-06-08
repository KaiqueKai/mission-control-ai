import random

def coletar():
    return {
        "temperatura": random.randint(20, 90),
        "energia": random.randint(10, 100),
        "latencia": random.randint(50, 400)
    }