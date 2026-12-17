class Apartamento:
    def __init__(self): self.energia=0;self.agua=0;self.pessoas=0;self.trancado=True
    def consumir(self,kwh,litros): self.energia+=kwh;self.agua+=litros;return self.energia,self.agua
    def entrar(self,autorizado): 
        if autorizado: self.pessoas+=1;return True
        return False
    def vigia(self): return {"pessoas":self.pessoas,"trancado":self.trancado,"energia":self.energia,"agua":self.agua}
