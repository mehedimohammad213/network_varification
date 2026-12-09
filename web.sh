#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"
./.venv/Scripts/python.exe run_web.py
