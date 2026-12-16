#!/usr/bin/env python3

import json
import os
import shutil
import math
import subprocess
import sys

RIFT = os.environ.get("RIFT_BIN") or shutil.which("rift-cli") or "rift-cli"

DIRECTIONS = {
    "left": (-1, 0),
    "right": (1, 0),
    "up": (0, -1),
    "down": (0, 1),
}


def query(*args):
    result = subprocess.run(
        [RIFT, *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(result.stdout)


def window_key(window_id):
    return (window_id["pid"], window_id["idx"])


def center(frame):
    x = frame["origin"]["x"]
    y = frame["origin"]["y"]
    w = frame["size"]["width"]
    h = frame["size"]["height"]
    return (x + w / 2, y + h / 2)


def find_neighbor(current, candidates, direction):
    dx, dy = DIRECTIONS[direction]
    cf = current["frame"]

    cx, cy = center(cf)
    cleft = cf["origin"]["x"]
    ctop = cf["origin"]["y"]
    cright = cleft + cf["size"]["width"]
    cbottom = ctop + cf["size"]["height"]

    possible = []

    for candidate in candidates:
        if window_key(candidate["id"]) == window_key(current["id"]):
            continue

        f = candidate["frame"]
        x, y = center(f)

        primary = (x - cx) * dx + (y - cy) * dy
        if primary <= 0:
            continue

        left = f["origin"]["x"]
        top = f["origin"]["y"]
        right = left + f["size"]["width"]
        bottom = top + f["size"]["height"]

        if direction in ("left", "right"):
            perpendicular_gap = max(
                0, max(ctop, top) - min(cbottom, bottom)
            )
            primary_gap = (
                max(0, cleft - right)
                if direction == "left"
                else max(0, left - cright)
            )
        else:
            perpendicular_gap = max(
                0, max(cleft, left) - min(cright, right)
            )
            primary_gap = (
                max(0, ctop - bottom)
                if direction == "up"
                else max(0, top - cbottom)
            )

        distance = math.hypot(x - cx, y - cy)

        possible.append(
            ((perpendicular_gap, primary_gap, distance), candidate)
        )

    if not possible:
        return None

    return min(possible, key=lambda item: item[0])[1]


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in DIRECTIONS:
        raise SystemExit("Usage: directional_swap.py left|right|up|down")

    direction = sys.argv[1]

    layout = query("query", "layout")
    windows = query("query", "windows")

    tiled_ids = {
        window_key(wid)
        for wid in layout.get("tiled_windows", [])
    }

    candidates = [
        w for w in windows
        if window_key(w["id"]) in tiled_ids
        and not w.get("is_floating", False)
        and "frame" in w
    ]

    focused_id = (
        layout.get("focused_window")
        or layout.get("selected_window")
    )

    if focused_id is None:
        focused = next(
            (w for w in candidates if w.get("is_focused")),
            None,
        )
    else:
        focused = next(
            (w for w in candidates
             if window_key(w["id"]) == window_key(focused_id)),
            None,
        )

    if focused is None:
        raise SystemExit("No focused tiled window found.")

    neighbor = find_neighbor(focused, candidates, direction)

    if neighbor is None:
        raise SystemExit(f"No tiled neighbor {direction}.")

    subprocess.run(
        [
            RIFT,
            "execute",
            "layout",
            "swap-windows",
            json.dumps(focused["id"]),
            json.dumps(neighbor["id"]),
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
