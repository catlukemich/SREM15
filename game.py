import pygame

from gameplay.building_placer import BuildingPlacer


from utils.vec3 import vec3
from utils.vec2 import vec2


class Game():

    def __init__(self):
        # Framework initialization
        pygame.init()
        screen = pygame.display.set_mode((1200,600))
        pygame.display.set_caption("SREM 1COMMA5")

        # Arrays of additional entities that can handle events, get updated or get drawn:
        self.handlables  = [] # <-- Additional handlables for the game.
        self.updateables = [] # <-- Additional updateables for the game.
        self.drawables   = [] # <-- Additional drawables for the game.


        # Pygame-gui initialization (imports and instances):
        # 1. The pygame_gui - for UIManager
        # 2. The gui module - for GUI itself
        import pygame_gui
        from gui.gui import GUI

        self.ui_manager = pygame_gui.UIManager((1200, 600), theme_path="gui/theme.json")
        self.gui = GUI(self)

        # Subsystems initialization (imports and instances):
        # 1. Isometric scene
        # 2. Isometric grid
        # 3. Isometric viewport
        # 4. Isometric scroller
        # 5. Isometric zoomer
        from isometric.iso_scene import IsoScene
        from isometric.iso_grid import Grid
        from isometric.viewport import Viewport
        from isometric.scroller import Scroller
        from isometric.zoomer import Zoomer
        
        self.scene = IsoScene()
        self.grid = Grid()
        self.viewport = Viewport(screen, self.scene, self.grid)
        self.scroller = Scroller(self.viewport)
        self.zoomer = Zoomer(self.viewport)

        # Gameplay elements initialization:
        # 1. Player initialization:
        # 2. World initialization - terrain sprite and moving indicator, see in event loop:
        # 3. Roads initialization - roads placer that places roads in the grid.
        from gameplay.world import World
        from gameplay.player import Player
        from gameplay.road_placer import RoadPlacer
        from isometric.iso_sprite import IsoSprite

        indicator = IsoSprite("assets/indicator.png", layer=2)
        indicator.pickable = False
        self.scene.addSprite(indicator)
        self.road_placer = RoadPlacer(self)
        self.road_placer.roadsFromJson("assets/roads.json")
        self.road_placer.placeStreetLights()
        
        self.world = World(self)
        self.player = Player(self)
        
        # Game loop logic:
        self.looping = True         # <-- A flag inidicating if the loop should be running.
        clock = pygame.time.Clock() # <-- Clock for delta time calculation (delta time in milliseconds)
        delta_time : float = 0      # <-- Delta time in milliseconds between each game loop iteration.
        while self.looping:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.looping = False
                if event.type == pygame.MOUSEMOTION:
                    from utils.vec2 import vec2
                    location = self.viewport.unproject(vec2(event.pos[0], event.pos[1]))
                    indicator.setLocation(location)

                consumed = self.ui_manager.process_events(event)                
                if consumed:
                    events.remove(event)


            pygame.display.get_surface().fill((9,110,190)) # pyright: ignore

            self.updateExecutors(delta_time)

            self.ui_manager.update(delta_time)
            self.gui.onloop(events)
            self.scene.update(delta_time)
            consumed = self.player.onloop(events)
            if not consumed:
                self.zoomer.onloop(events)
            self.scroller.onloop(events)
            self.viewport.onloop(events)
            self.ui_manager.draw_ui(screen)


            pygame.display.flip()
            delta_time = clock.tick(30)

 
    def updateExecutors(self, time_millis):
        from utils.fire_executor import FireExecutor
        from utils.interval_executor import IntervalExecutor
        from utils.lerp_executor import LerpExecutor
        from utils.timeout_executor import TimeoutExecutor
        for executor in TimeoutExecutor.executors:
            executor.update(time_millis)
        for executor in LerpExecutor.executors:
            executor.update(time_millis)
        for executor in IntervalExecutor.executors:
            executor.update(time_millis)
        for executor in FireExecutor.executors:
            executor.update(time_millis)
        


if __name__ == "__main__":
    game = Game()
    
