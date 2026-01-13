from PIL import Image #importa o objeto imagem da bibliotexa Pillow(serve para abrir e manipular imagens)
import numpy as np #importa Numpy biblioteca de matrizes / a imagem é uma matriz
from domain.digit_image import DigitImage #importa a classe DigitImage


class ImageLoader:
    def load(self, path: str) -> DigitImage:
        img = Image.open(path).convert("L")
        array = np.array(img)

        height, width = array.shape
        pixels = array.flatten().tolist()

        return DigitImage(
            pixels=pixels, 
            width=width,
            height=height
        )