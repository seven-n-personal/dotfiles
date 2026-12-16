#!/bin/sh
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

source "$CONFIG_DIR/colors.sh"

YABAI_BIN="${YABAI_BIN:-yabai}"
SPACES_JSON=$("$YABAI_BIN" -m query --spaces) || exit 1
FOCUSED=$(echo "$SPACES_JSON" | jq -r '.[] | select(."has-focus" == true) | .index')

# 34 frames tuned for 120Hz compact UI
UPDATE_CMD="sketchybar --animate cubic 34"

for space in $(echo "$SPACES_JSON" | jq -r '.[].index'); do
  if [ "$space" = "$FOCUSED" ]; then
    UPDATE_CMD="$UPDATE_CMD --set space.$space \
      background.drawing=on \
      background.color=0x3df5f6f8 \
      background.border_width=1 \
      background.border_color=0x66f5f6f8 \
      icon.color=0xfff4f6f8"
  else
    UPDATE_CMD="$UPDATE_CMD --set space.$space \
      background.drawing=on \
      background.color=$TRANSPARENT \
      background.border_width=1 \
      background.border_color=0x223a4048 \
      icon.color=$ITEM_COLOR_DIM"
  fi
done

eval "$UPDATE_CMD"
