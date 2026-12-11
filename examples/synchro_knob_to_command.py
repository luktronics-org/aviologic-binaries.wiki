import math

STEP = math.radians(10)  # one click of X-Plane's heading bug per 10° turned


class Logic:
    """A heading knob read by a resolver input steps X-Plane's heading bug."""

    def __init__(self):
        self.up = self.sim.xplane.command("sim/autopilot/heading_up")
        self.down = self.sim.xplane.command("sim/autopilot/heading_down")
        self.last = None

    async def update(self):
        knob = self.vars.hdg_knob
        if not knob.is_valid:           # no excitation on the resolver
            return
        position = knob.multiturn_pos   # radians, counting whole turns too
        if self.last is None:
            self.last = position
        while position - self.last >= STEP:
            self.up.once()
            self.last += STEP
        while self.last - position >= STEP:
            self.down.once()
            self.last -= STEP
