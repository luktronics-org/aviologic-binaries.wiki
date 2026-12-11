from resources.libs.arinc_lib.arinc_lib import ArincLabel


class Logic:
    """Every word received on the raw RX port efis_raw, printed (turn Debug on to see it)."""

    def __init__(self):
        self.rx = None

    async def update(self):
        if self.rx is None:
            self.rx = self.ports.efis_raw.reader()  # None until the card has set the port up
            if self.rx is None:
                return
        while True:
            try:
                word, timestamp_ms = self.rx.popleft()
            except IndexError:  # nothing more for now
                break
            _parity, ssm, data, sdi, label = ArincLabel.Base.unpack_oct(word)
            print(f"label {label} sdi {sdi} ssm {ssm} data {data:#x}")
