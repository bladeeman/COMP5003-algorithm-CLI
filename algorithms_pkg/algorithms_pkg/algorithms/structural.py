class EU_Socket:
    """
    Incompatible.
    Provides electricity at 230V.
    """
    def voltage(self) -> int:
        return 230
    
class US_Device:
    """
    Expects 120V power source.
    """
    def plug_in(self, power_source) -> None:
        voltage = power_source.voltage()
        if voltage != 120:
            raise ValueError(f"Unsupported voltage: {voltage}")
        print(f"US device running on {voltage}")


class US_Adapter:
    """
    Adapter to convert EU Socket (230V)
    to a US compatible 120V
    """
    def __init__(self, eu_socket: EU_Socket):
        self._socket = eu_socket

    def voltage(self) -> int:
        raw_voltage = self._socket.voltage()
        print(f"Adapter received {raw_voltage}V")
        return self._convert_voltage(raw_voltage)
    
    def _convert_voltage(self, voltage: int) -> int:
        if voltage == 230:
            return 120
        raise ValueError("Unsupported input voltage")
    

def run() -> None:
    socket = EU_Socket()
    adapter = US_Adapter(socket)
    device = US_Device()
    device.plug_in(adapter)

if __name__ == "__main__":
    run()