
import numpy as np
import av

from streamlit_webrtc import AudioProcessorBase


class BrowserAlarmProcessor(AudioProcessorBase):

    def __init__(self, alarm_event):
        self.alarm_event = alarm_event
        self.sample_rate = 48000
        self.phase = 0

    def recv(self, frame):

        audio = frame.to_ndarray()
        samples = audio.shape[-1]

        if self.alarm_event.is_set():

            frequency = 1000
            volume = 0.25

            t = (
                np.arange(samples) + self.phase
            ) / self.sample_rate

            signal = (
                volume * np.sin(2 * np.pi * frequency * t)
            )

            self.phase += samples

            signal = np.tile(signal, (audio.shape[0], 1))

            output = (
                signal * 32767
            ).astype(np.int16)

            output = output.reshape(audio.shape)

        else:

            output = np.zeros_like(audio, dtype=np.int16)

        new_frame = av.AudioFrame.from_ndarray(
            output,
            format="s16",
            layout=frame.layout.name
        )

        new_frame.sample_rate = self.sample_rate

        return new_frame
