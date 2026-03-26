from __future__ import annotations

import math
import array
import pygame


class Sfx:
    def __init__(self) -> None:
        self.enabled = False
        self.ok = None
        self.win = None
        self.tick = None

    def setup(self) -> None:
        try:
            pygame.mixer.init(frequency=44100, size=-16, channels=1)
            self.ok = self._tone(660, 0.08, 0.5)
            self.tick = self._tone(380, 0.06, 0.4)
            self.win = self._chime([523, 659, 784], 0.10)
            self.enabled = True
        except pygame.error:
            self.enabled = False

    def _tone(self, freq: int, seconds: float, volume: float) -> pygame.mixer.Sound:
        sample_rate = 44100
        n = int(sample_rate * seconds)
        data = array.array("h")
        amp = int(32767 * volume)
        for i in range(n):
            sample = int(amp * math.sin(2 * math.pi * freq * i / sample_rate))
            data.append(sample)
        return pygame.mixer.Sound(buffer=data.tobytes())

    def _chime(self, freqs: list[int], each: float) -> pygame.mixer.Sound:
        sample_rate = 44100
        data = array.array("h")
        for freq in freqs:
            n = int(sample_rate * each)
            amp = int(32767 * 0.4)
            for i in range(n):
                data.append(int(amp * math.sin(2 * math.pi * freq * i / sample_rate)))
        return pygame.mixer.Sound(buffer=data.tobytes())

    def play_ok(self) -> None:
        if self.enabled and self.ok:
            self.ok.play()

    def play_tick(self) -> None:
        if self.enabled and self.tick:
            self.tick.play()

    def play_win(self) -> None:
        if self.enabled and self.win:
            self.win.play()
