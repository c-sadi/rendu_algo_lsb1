from PIL import Image
import numpy

# Fonction pour convertir les valeurs des pixels en paire 

def get_even_image (image_array):
    return image_array - image_array %2

# Fonction pour convertir un texte en binaire

def convert_text_to_binary (text) : 
    str_bits = "".join([bin(ord(char))[2:].zfill(21) for char in text])	
    list_of_bits = [int(bit) for bit in str_bits]
    return list_of_bits

# Fonction pour encoder un message binaire en coefficient paire

def watermarked_image (image_array, text):
    get_even_image_array = get_even_image (image_array)
    list_of_bits = convert_text_to_binary (text)

    number_rows, number_cols, number_canals = get_even_image_array.shape

    for row in range (0,number_rows):
        for col in range (0,number_cols):
            for canal in range (0,number_canals):
                if list_of_bits :
                    get_even_image_array [row][col][canal] += list_of_bits.pop(0)
                if list_of_bits :
                    print ("Ecriture du message incomplète")

    Image.fromarray(get_even_image_array).save('image_watermarked.png')


# Fonction pour encoder un message sur mon image 

def get_message_from_watermarked_image (image_watermarked_array):
    binary_message = "".join(str(bit) for bit in image_watermarked_array.flatten() %2)

    list_of_char=[]
    for index in range (0, len(binary_message),21) :
        binary_token = binary_message [index :index+21]
        list_of_char.append(chr(int(binary_token, 2)))

        if binary_token == 0*21 : 
            break
    return "".join(list_of_char)


if __name__ == "__main__":
    # Charger l'image et la convertir en RGB 
    image = Image.open("./image.png").convert('RGB')

    # Conversion de l'image en un array pour les valeurs des pixels
    image_array = numpy.array(image)

    watermarked_image (image_array, text="bonjour")

    image_watermarked = Image.open("./image_watermarked.png").convert('RGB')
    image_watermarked_array = numpy.array(image_watermarked)
    print(get_message_from_watermarked_image(image_watermarked_array))


