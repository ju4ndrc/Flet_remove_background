from pathlib import Path
from rembg import remove

class BgRemover:
    #variables de clase
    SUPPORTED_EXTENTIONS = ('.png','.jpg','.jpeg','.bmp')

    def __init__(self,inputFolder,outputFolder):
        
        #variables de instancia

        self.inputFolder = inputFolder

        self.outputFolder = outputFolder
        #Este es un metodo privado; por ende no se debe utilizar para instanciar etc ; unicamente para que la clase trabaje con el internamente
    
    def remove_bg(self,inputFolder,outputFolder):
        #r = lectura
        #b = binarios
        with open(inputFolder, 'rb')as inp, open(outputFolder,'wb') as outp:
            #primero elimiar el fondo
            output = remove(inp.read())
            outp.write(output)

remove_file = BgRemover('input1.png','input2.png')

remove_file.remove_bg('lion.jpeg','lion_sin_fondo.jpeg')

# Ejemplo
# newBack = BgRemover('input1','input2')
# print(newBack.inputFolder,newBack.outputFolder,newBack.SUPPORTED_EXTENTIONS)