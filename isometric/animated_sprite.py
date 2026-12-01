


from isometric.iso_sprite import IsoSprite


class AnimatedSprite(IsoSprite):

    def __init__(self, frames, name="IsoSprite", layer=0):
        super().__init__(frames[0], name, layer)
        self.frames = frames
        self.time_so_far = 0
        self.frame_duration = 100
        self.current_frame_index = 0
        self.outline(0)

    def update(self, delta_millis):
        
        super().update(delta_millis)
        if self.time_so_far > self.frame_duration:
            self.current_frame_index += 1
            self.current_frame_index = self.current_frame_index % len(self.frames)
            current_frame = self.frames[self.current_frame_index]
            self.setImage(current_frame)
            self.time_so_far = 0

        self.time_so_far += delta_millis
    