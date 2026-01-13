class DigitImage: #cada objeto será uma imagem de dígito
    def __init__(self, pixels, width, height): #construtor, roda toda vez que cria um novo objeto
        self._pixels = pixels #self é o próprio objeto que está sendo criado, (_) significa que é algo interno e não mexa diretamente
        self._width = width 
        self._height = height

    @property #transforma o método pixels() em um atributo de leitura // encapsulamento + controle de acesso 
    def pixels(self):
        return self._pixels
    
    @property
    def width(self):
        return self._width
    
    @property
    def heigth(self):
        return self._height
    
    def summary(self): #retorna um resumo do objeto
        return {
            "width": self._width, 
            "height": self._height, 
            "total_pixels": len(self._pixels) #retorna o número de itens(comprimento) de um objeto / pixels é uma lista ou sequência 
        }
