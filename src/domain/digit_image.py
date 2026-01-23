class DigitImage: #cada objeto será uma imagem de dígito
    def __init__(self, pixels: list[int], width: int, height: int): #construtor, roda toda vez que cria um novo objeto
        if width <= 0:
            raise ValueError("width must be a positve integer")       
        if height <= 0:
            raise ValueError("height must be a positive integer")
        
        if not isinstance(pixels, list): #validação tipo do pixel
            raise TypeError(f"pixels must be a list[int]")
        
        expected_len = width*height  #Area da imagem/ quantidade de pixels 
        if len(pixels) != expected_len:
            raise ValueError(f"pixels length must be width*height")
        
        for i, p in enumerate(pixels):
            if not isinstance(p, int):
                raise TypeError(f"pixel at index {i} must be int")
            if p < 0 or p > 255:
                raise ValueError(f"pixel at index {i} must be between 0 and 255, got X")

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
