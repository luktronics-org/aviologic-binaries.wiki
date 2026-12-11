class Logic:
    """The older way, still supported: values named in a simulator file's "datarefs"."""

    async def update(self):
        # sim/xplane.json: "datarefs": {"ias": {"path": "sim/flightmodel/position/indicated_airspeed", ...}}
        self.vars.adc.cas.value = self.datarefs.xplane.ias.value
