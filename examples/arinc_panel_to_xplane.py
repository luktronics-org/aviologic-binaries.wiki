class Logic:
    """The heading selected on the MCP panel (ARINC, received) sent to X-Plane's autopilot."""

    def __init__(self):
        self.ap_heading = self.sim.xplane.dataref("sim/cockpit/autopilot/heading_mag", write=True)
        self.sent = None

    async def update(self):
        mcp_hdg = self.vars.mcp.mcp_hdg
        if mcp_hdg.is_timeout:          # the panel stopped sending
            return
        heading = mcp_hdg.value % 360
        if heading != self.sent:        # send changes only
            self.ap_heading.value = heading
            self.sent = heading
