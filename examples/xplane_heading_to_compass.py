import math


class Logic:
    version = "v1.0.0"
    loop_period_ms = 20

    def __init__(self):
        self.heading = self.sim.xplane.dataref(
            "sim/cockpit2/gauges/indicators/heading_AHARS_deg_mag_pilot", default=0.0)

    async def update(self):
        self.vars.compass.value = math.radians(self.heading.value)
