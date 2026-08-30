import random

#Classe mãe <Personagem> vai definir a estrutura das outras classes que serão derivadas.

class Personagem:
    def __init__(self, nome, hp, nivel):

        self.__nome = nome
        self.__hp = hp
        self.__nivel = nivel
        pass

    @property
    def get_nome(self):
        return self.__nome
    @property
    def get_hp(self):
        return self.__hp
    @property
    def get_nivel(self):
        return self.__nivel

    def exibir(self):
        return f'Nome: {self.get_nome}\nHP: {self.get_hp}\nNível: {self.get_nivel}'


    def atacar(self, alvo):
        dano = random.randint(self.get_nivel * 2, self.get_nivel * 3)
        hp_restante = alvo.decremento(dano)
        print(f'{self.get_nome} atacou {alvo.get_nome} e causou {dano} de dano\n')

    def ataque_especial(self, alvo):
        dano = random.randint(self.get_nivel * 5, self.get_nivel * 6)
        hp_restante = alvo.decremento(dano)
        print(f'{self.get_nome} atacou {alvo.get_nome} e causou {dano} de dano\n ')


    def decremento(self, dano):
        self.__hp -= dano
        if self.__hp < 0:
            self.__hp = 0

    def subir_nivel(self):
        sub = self.__nivel = self.__nivel + 1
        return sub

class Heroi(Personagem):
    def __init__(self, nome, hp, nivel, habilidade):
        super().__init__(nome, hp, nivel)
        self.__habilidade = habilidade


    def habilidade(self):
        return self.__habilidade


    def exibir(self):
        return f'{super().exibir()}\nHabilidade: {self.habilidade()}\n'


class Adversario(Personagem):
    def __init__(self, nome, hp, nivel, tipo):
        super().__init__(nome, hp, nivel)
        self.__tipo = tipo


    def tipo(self):
        return self.__tipo

    def exibir(self):
            return f'{super().exibir()}\nTipo: {self.tipo()}'


class Jogo:
    """ Classe Orquestradora """

    def __init__(self):
        self.heroi = Heroi('Ichigo', 100, 6, 'Getsuga Tenshõ')
        self.inimigo = Adversario('Yhwach', 100, 3, 'Rei dos Quincys')


    def iniciar_batalha(self):
        print('Iniciando a batalha!')

        while self.heroi.get_hp > 0 and self.inimigo.get_hp > 0:
            print(f'Detalhes dos personagens = {self.heroi.exibir()}\n{self.inimigo.exibir()}')

            input('Pressione Enter para atacar...')
            escolher_ataque = input('Escolha o seu ataque: [1]. Ataque básico, [2]. Ataque especial\n#')
            
            if escolher_ataque == '1':
                self.heroi.atacar(self.inimigo)
                self.inimigo.atacar(self.heroi)
            elif escolher_ataque == '2':
                self.heroi.ataque_especial(self.inimigo)
                self.inimigo.atacar(self.heroi)
            if self.inimigo.get_hp <= 0:
                print(f'Parabéns! Você subiu de nivel: {self.heroi.subir_nivel()}')
                print('Parabéns, você venceu a batalha!')

jogo = Jogo()
jogo.iniciar_batalha()