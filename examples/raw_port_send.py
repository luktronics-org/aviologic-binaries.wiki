from resources.libs.arinc_lib.arinc_lib import ArincLabel


class Logic:
    """A word built by hand, sent once a second on the raw TX port fms_out."""

    loop_period_ms = 1000

    async def update(self):
        word = ArincLabel.Base.pack_oct(270, ssm=0, sdi=0, data=0b101)  # label 270, bits set
        self.ports.fms_out.send(word)
