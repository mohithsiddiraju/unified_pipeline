
import asyncio, uuid, os
from fastapi import FastAPI, UploadFile, File, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pipeline.core import Pipeline

app = FastAPI(title='Unified Neural Pipeline (patched)')

app.mount('/static', StaticFiles(directory=os.getcwd()), name='static')

CFG = {}
PIPE = Pipeline()

@app.get("/")
async def root():
    return HTMLResponse("<h2>Unified Neural Pipeline</h2><a href='/static/timeline.html'>Timeline</a>")

@app.get("/health")
async def health():
    return {"status":"ok"}

@app.post("/api/v1/process")
async def process_upload(mixture: UploadFile = File(...), target: UploadFile = File(...)):
    return [{"msg":"stub"}]

@app.websocket("/ws/stream")
async def ws_stream(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            await ws.receive_bytes()
            await ws.send_json({"status":"processed_chunk"})
    except WebSocketDisconnect:
        return
