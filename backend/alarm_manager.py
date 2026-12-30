import pygame


class AlarmManager:

    def __init__(self, alarm_path="alarm.wav"):

        if not pygame.mixer.get_init():
            pygame.mixer.init()

        self.alarm = pygame.mixer.Sound(alarm_path)
        self.channel = None

    def start(self):

        if self.channel is None or not self.channel.get_busy():
            self.channel = self.alarm.play(loops=-1)

    def stop(self):

        if self.channel is not None:
            self.channel.stop()
            self.channel = None