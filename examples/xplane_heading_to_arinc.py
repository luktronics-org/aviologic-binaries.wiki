class Logic:
    """X-Plane's magnetic heading on the IRS's heading label (hdg_m)."""

    def __init__(self):
        self.heading = self.sim.xplane.dataref(
            "sim/cockpit2/gauges/indicators/heading_AHARS_deg_mag_pilot", hz=20)

    async def update(self):
        hdg_m = self.vars.irs.hdg_m
        if not self.sim.xplane.ready:  # X-Plane not running, or no value yet
            hdg_m.ssm = 0              # Failure Warning: the instrument shows its flag
            return
        heading = self.heading.value   # 0 to 360
        if heading > 180:
            heading -= 360             # the label holds -180 to +180
        hdg_m.ssm = 3                  # Normal Operation
        hdg_m.value = heading
