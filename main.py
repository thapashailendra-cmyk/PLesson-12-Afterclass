from abc import ABC, abstractmethod
# — ABSTRACT BASE CLASS (Parent) —
class Instrument(ABC):
    # Parent constructor
    def __init__(self, name, instrument_type):
        self.name = name
        self.instrument_type = instrument_type
    # Common method
    def display(self):
        print(f"Instrument: {self.name} | Type: {self.instrument_type}")
    # Abstract method
    @abstractmethod
    def play_sound(self):
        pass
# — CHILD CLASS 1 —
class Guitar(Instrument):
    def __init__(self, name, instrument_type, strings):
        super().__init__(name, instrument_type)
        self.strings = strings
    def play_sound(self):
        print(f"{self.name} ({self.strings} strings) plays: Strum! Strum!")
# — CHILD CLASS 2 —
class Piano(Instrument):
    def __init__(self, name, instrument_type, keys):
        super().__init__(name, instrument_type)
        self.keys = keys
    def play_sound(self):
        print(f"{self.name} ({self.keys} keys) plays: Ding! Dong!")
# — CHILD CLASS 3 —
class Drum(Instrument):
    def __init__(self, name, instrument_type, size):
        super().__init__(name, instrument_type)
        self.size = size
    def play_sound(self):
        print(f"{self.name} ({self.size}) plays: Boom! Boom!")
# — CREATE OBJECTS & RUN THE SHOW —
guitar = Guitar("Acoustic Guitar", "String", 6)
piano = Piano("Grand Piano", "Keyboard", 88)
drum = Drum("Bass Drum", "Percussion", "Large")
print("=== Music Instrument Sound Show ===\n")
for instrument in [guitar, piano, drum]:
    instrument.display()
    instrument.play_sound()
    print()