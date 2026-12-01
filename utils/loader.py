import pygame


cache = {} #<-- Cache, map from path(string) to image(pygame surface)

def loadImage(path) -> pygame.Surface:
    ''' Load image from given path (.png, .jpg or other pygame supported format)'''
    if path in cache:
        return cache[path]
    else:
        image = pygame.image.load(path).convert_alpha()
        cache[path] = image
        return image



def loadFrames(partial_path, num_frames):
    ''' Load frames for animated sprites and other animations handlers. (only pygame supported formats) '''
    frames = [] # <-- The resulting frames array
    for i in range(1, num_frames + 1): # <-- The frames filenames are numbered from 1 (so the 1 offset)
        file_path = partial_path + "_%04d" % i + ".png"
        frame = loadImage(file_path)
        frames.append(frame)
    return frames


if __name__ == "__main__":
    # loadFrames("somepath", 20)
    pass