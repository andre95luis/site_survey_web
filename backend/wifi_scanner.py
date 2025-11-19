import platform
import subprocess
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class WifiNetwork:
    ssid: str
    bssid: str
    signal_dbm: Optional[float]
    signal_pct: Optional[int]
    channel: Optional[int]
    freq_mhz: Optional[int]


def _run_command(cmd: list[str]) -> str:
    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        shell=False
    )
    if result.returncode != 0:
        raise RuntimeError(f"Erro ao executar comando: {result.stderr}")
    return result.stdout


def scan_wifi() -> List[WifiNetwork]:
    system = platform.system().lower()
    if system == "windows":
        return _scan_windows()
    elif system == "linux":
        return _scan_linux_nmcli()
    elif system == "darwin":
        return _scan_mac_airport()
    else:
        raise NotImplementedError(f"Sistema operacional não suportado: {system}")


# ---------- WINDOWS ----------

def _scan_windows() -> List[WifiNetwork]:
    """
    netsh wlan show networks mode=Bssid
    (mantido aqui para compatibilidade se rodar em Windows)
    """
    output = _run_command(["netsh", "wlan", "show", "networks", "mode=Bssid"])
    lines = output.splitlines()

    networks: List[WifiNetwork] = []
    current_ssid = None

    for raw_line in lines:
        line = raw_line.strip()
        lower = line.lower()

        if line.startswith("SSID ") and ":" in line:
            parts = line.split(":", 1)
            current_ssid = parts[1].strip()

        elif lower.startswith("bssid ") and ":" in line:
            parts = line.split(":", 1)
            bssid = parts[1].strip()
            networks.append(
                WifiNetwork(
                    ssid=current_ssid or "",
                    bssid=bssid,
                    signal_dbm=None,
                    signal_pct=None,
                    channel=None,
                    freq_mhz=None,
                )
            )

        elif (lower.startswith("signal") or lower.startswith("sinal")) and ":" in line and networks:
            parts = line.split(":", 1)
            try:
                pct = int(parts[1].strip().replace("%", "").strip())
            except ValueError:
                pct = None

            net = networks[-1]
            net.signal_pct = pct
            net.signal_dbm = (pct / 2.0) - 100.0 if pct is not None else None

        elif (lower.startswith("channel") or lower.startswith("canal")) and ":" in line and networks:
            parts = line.split(":", 1)
            try:
                networks[-1].channel = int(parts[1].strip())
            except ValueError:
                networks[-1].channel = None

    return networks


# ---------- LINUX (NMCLI) ----------
# ---------- LINUX (NMCLI) ----------

def _scan_linux_nmcli() -> List[WifiNetwork]:
    """
    Usa: nmcli -t -f SSID,BSSID,SIGNAL,CHAN,FREQ device wifi list

    Formato (exemplo real do seu Ubuntu):

        TOTVS BYOD:20\\:CC\\:27\\:60\\:60\\:6F:72:112:5560 MHz

    Interpretação:
        SSID   = TOTVS BYOD
        BSSID  = 20:CC:27:60:60:6F
        SIGNAL = 72
        CHAN   = 112
        FREQ   = 5560 MHz
    """
    cmd = ["nmcli", "-t", "-f", "SSID,BSSID,SIGNAL,CHAN,FREQ", "device", "wifi", "list"]
    output = _run_command(cmd)
    networks: List[WifiNetwork] = []

    for raw_line in output.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        parts = line.split(":")
        # Esperado: [SSID, 20\, CC\, 27\, 60\, 60\, 6F, SIGNAL, CHAN, FREQ]
        if len(parts) < 10:
            # formato inesperado, pula
            continue

        ssid = parts[0].strip()

        # BSSID é composto pelos 6 próximos pedaços, removendo as barras
        bssid_octets = [p.replace("\\", "").strip() for p in parts[1:7]]
        bssid = ":".join(bssid_octets)

        # SIGNAL (0–100)
        try:
            signal_pct = int(parts[7].strip())
        except ValueError:
            signal_pct = None

        signal_dbm = (signal_pct / 2.0 - 100.0) if signal_pct is not None else None

        # Canal
        try:
            channel = int(parts[8].strip())
        except ValueError:
            channel = None

        # Frequência: "5560 MHz" -> 5560
        freq_str = parts[9].replace("MHz", "").strip()
        try:
            freq_mhz = int(freq_str)
        except ValueError:
            freq_mhz = None

        networks.append(
            WifiNetwork(
                ssid=ssid,
                bssid=bssid,
                signal_dbm=signal_dbm,
                signal_pct=signal_pct,
                channel=channel,
                freq_mhz=freq_mhz,
            )
        )

    return networks