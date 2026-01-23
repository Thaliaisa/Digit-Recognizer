from infrastructure.image_loader import ImageLoader
from domain.digit_image import DigitImage


"""def main():
    loader = ImageLoader()
    image = DigitImage(pixels=[2, 255, 9, 3, 6, 9], width=2, height=3)
    
    print(image.summary())

if __name__=="__main__":
    main()"""

def run_test(description, func):
    print(f"\nTESTE: {description}")
    try:
        func()
        print("PASSOU")
    except Exception as e:
        print(f" ERRO: {type(e).__name__} - {e}")

def test_valid_image():
    pixels = [50] * 50  # 50 pixels
    DigitImage(pixels=pixels, width=5, height=10)


def test_invalid_pixel_length():
    DigitImage(pixels=[50], width=5, height=10)


def test_invalid_width():
    DigitImage(pixels=[50], width=0, height=1)


def test_pixel_out_of_range():
    DigitImage(pixels=[300], width=1, height=1)

def main():
    run_test("Imagem válida", test_valid_image)
    run_test("Pixels com tamanho errado", test_invalid_pixel_length)
    run_test("Width inválido", test_invalid_width)
    run_test("Pixel fora do intervalo", test_pixel_out_of_range)

if __name__ == "__main__":
    main()

