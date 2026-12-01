from .timeout_executor import TimeoutExecutor

class FireExecutor():
    ''' Fire executor fires every ms interval for a given time'''
    executors = []


    def __init__(self, shots_interval, duration, callback):
        self.shots_interval = shots_interval
        self.time = 0
        self.last_shot_time = 0
        self.duration = duration
        self.callback = callback

    def update(self, delta_millis):
        if self.time < self.duration:
            if self.time > self.last_shot_time + self.shots_interval:
                self.last_shot_time = self.time
                self.callback()
        if self.time > self.duration:
            FireExecutor.executors.remove(self)
        self.time += delta_millis

    @staticmethod
    def run_fires(shots_interval, duration, callback):
        fire_executor = FireExecutor(shots_interval, duration, callback)
        FireExecutor.executors.append(fire_executor)
        

    @staticmethod
    def run_fires_delayed(delay, shots_interval, duration, callback):
        def run_fires():
            FireExecutor.run_fires(shots_interval, duration, callback)

        TimeoutExecutor.run_timeout(delay, run_fires)