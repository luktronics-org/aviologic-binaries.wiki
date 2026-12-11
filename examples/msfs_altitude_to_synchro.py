import math


class Logic:
    """MSFS's altitude on an altimeter drum driven by a synchro: one turn per 1000 ft."""

    def __init__(self):
        self.altitude = self.sim.msfs.dataref("INDICATED ALTITUDE", unit="feet", default=0.0)

    async def update(self):
        turns = self.altitude.value / 1000.0
        self.vars.alt_drum.value = turns * 2 * math.pi  # synchro angles are in radians
