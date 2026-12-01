class LerpExecutor():

    executors = []

    def __init__(self, duration_millis, callback, completed_callback = None):
        self.duration = duration_millis
        self.time = 0
        self.callback = callback
        self.completed_callback = completed_callback

    def update(self, delta_millis):
            t = self.time / self.duration
            self.callback(t)
            if self.time > self.duration:
                if self.completed_callback:
                    self.completed_callback()
                LerpExecutor.executors.remove(self)
            self.time += delta_millis

    def cancel(self):
        LerpExecutor.executors.remove(self)

    def timeLeft(self):
        return self.duration - self.time

    @staticmethod
    def run_lerp(duration_millis, callback, completed_callback = None):
        lerp_executor = LerpExecutor(duration_millis, callback, completed_callback)
        LerpExecutor.executors.append(lerp_executor)
        return lerp_executor