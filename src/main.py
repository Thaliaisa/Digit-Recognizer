from infrastructure.image_loader import ImageLoader


def main():
    loader = ImageLoader()
    image = loader.load("test_digit.png")
    
    print(image.summary())

if __name__=="__main__":
    main()