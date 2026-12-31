
import os

# Use a dummy audio device on servers without speakers
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame


class AlarmManager:

    def __init__(self, alarm_path="alarm.wav"):

        self.alarm = None
        self.channel = None
        self.audio_available = False

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()

            self.alarm = pygame.mixer.Sound(alarm_path)
            self.audio_available = True

            print("Alarm system initialized successfully.")

        except Exception as e:
            print(f"Server audio unavailable: {e}")
            self.audio_available = False

    def start(self):

        if not self.audio_available:
            return

        if self.channel is None or not self.channel.get_busy():
            self.channel = self.alarm.play(loops=-1)

    def stop(self):

        if self.channel is not None:
            self.channel.stop()
            self.channel = None
