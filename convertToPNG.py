from PIL import Image
import os

for i, files in enumerate(os.listdir('C:\\Mini_Projects\\cardImages')):
    print(files)
    im = Image.open(f'cardImages\\{files}').convert("RGB")
    replaceType = ".webp"
    # newName = files.replace(replaceType, '.png')
    newName = f'{i}.png'
    im.save(f'PNGimagesIndex\\{newName}', 'png')