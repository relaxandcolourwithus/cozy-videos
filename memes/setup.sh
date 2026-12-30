#!/bin/sh
# Einmal je Sitzung: Zeichenbibliothek, Sprachmodell, Spracherkennung
set -e
cd "$(dirname "$0")"
npm i --prefix . --no-save --no-audit --no-fund @napi-rs/canvas
pip install --break-system-packages sherpa-onnx soundfile scipy numpy 2>&1 | tail -1
mkdir -p dl; B=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -d dl/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 ] || curl -sfL $B/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj -C dl
[ -d dl/sherpa-onnx-whisper-small ] || curl -sfL $B/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C dl
echo fertig
