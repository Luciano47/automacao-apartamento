from automacao import Apartamento
ok=sum(Apartamento().entrar(True) and not Apartamento().entrar(False) for _ in range(100))
print(f"{ok}/100")
