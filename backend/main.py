from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import csv
import io
import time
import os

from wifi_scanner import scan_wifi, WifiNetwork

app = FastAPI()

# Permitir acesso local do frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir frontend
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
def root():
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    return FileResponse(index_path)


# -------- MODELOS --------

class ClickPayload(BaseModel):
    x: int
    y: int
    ssid_target: Optional[str] = None


class Measurement(BaseModel):
    timestamp: str
    ssid: str
    bssid: str
    signal_dbm: Optional[float]
    signal_pct: Optional[int]
    channel: Optional[int]
    freq_mhz: Optional[int]
    canvas_x: int
    canvas_y: int


# Banco em memória
measurements: List[Measurement] = []


# -------- FUNÇÃO AUX --------

def select_best_network(networks: List[WifiNetwork]) -> WifiNetwork:
    def score(n: WifiNetwork):
        if n.signal_dbm is not None:
            return n.signal_dbm
        if n.signal_pct is not None:
            return (n.signal_pct / 2.0) - 100
        return -200
    return max(networks, key=score)


# -------- ENDPOINTS --------

@app.get("/api/scan")
def api_scan(ssid: Optional[str] = None):
    nets = scan_wifi()
    if ssid:
        nets = [n for n in nets if n.ssid == ssid]
    return [n.__dict__ for n in nets]


@app.post("/api/measurements", response_model=Measurement)
def api_add_measurement(payload: ClickPayload):
    nets = scan_wifi()
    if payload.ssid_target:
        nets = [n for n in nets if n.ssid == payload.ssid_target]

    if not nets:
        raise HTTPException(404, "SSID não encontrado")

    best = select_best_network(nets)
    m = Measurement(
        timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
        ssid=best.ssid,
        bssid=best.bssid,
        signal_dbm=best.signal_dbm,
        signal_pct=best.signal_pct,
        channel=best.channel,
        freq_mhz=best.freq_mhz,
        canvas_x=payload.x,
        canvas_y=payload.y,
    )
    measurements.append(m)
    return m


@app.get("/api/measurements", response_model=List[Measurement])
def api_list():
    return measurements


@app.delete("/api/measurements")
def api_clear():
    measurements.clear()
    return {"status": "ok"}


@app.get("/api/export")
def api_export():
    if not measurements:
        raise HTTPException(400, "Nenhum dado")

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "timestamp", "ssid", "bssid",
        "signal_dbm", "signal_pct",
        "channel", "freq_mhz",
        "canvas_x", "canvas_y"
    ])
    for m in measurements:
        writer.writerow([
            m.timestamp, m.ssid, m.bssid,
            m.signal_dbm, m.signal_pct,
            m.channel, m.freq_mhz,
            m.canvas_x, m.canvas_y,
        ])

    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=site_survey.csv"}
    )

