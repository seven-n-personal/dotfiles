#!/bin/sh
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

# This script is called when a space is clicked
YABAI_BIN="${YABAI_BIN:-yabai}"
"$YABAI_BIN" -m space --focus "$1"
