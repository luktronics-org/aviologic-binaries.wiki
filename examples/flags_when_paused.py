class Logic:
    """The IRS and the compass go quiet (their flags show) while X-Plane is paused or off."""

    def __init__(self):
        self.paused = self.sim.xplane.dataref("sim/time/paused", default=0)

    async def update(self):
        running = self.sim.xplane.is_online and not self.paused.value
        self.vars.irs.enable = running      # every label of the unit stops or sends
        self.vars.compass.enable = running  # the synchro output turns off or on
