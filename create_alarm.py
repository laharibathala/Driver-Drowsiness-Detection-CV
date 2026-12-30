import wave
import math
import struct

sample_rate = 44100
duration = 1.0
frequency = 1000

with wave.open("alarm.wav", "w") as alarm:
    alarm.setnchannels(1)
    alarm.setsampwidth(2)
    alarm.setframerate(sample_rate)

    for i in range(int(sample_rate * duration)):
        value = int(
            16000 * math.sin(
                2 * math.pi * frequency * i / sample_rate
            )
        )
        alarm.writeframesraw(struct.pack("<h", value))

print("Alarm sound created successfully!")