#!/bin/bash
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

# ─────────────────────────────────────────────
# Spaces (inactive = subtle, active = focused)
# ─────────────────────────────────────────────

YABAI_BIN="${YABAI_BIN:-yabai}"
SPACE_JSON=$("$YABAI_BIN" -m query --spaces) || exit 1
SPACE_ITEMS=()

while IFS= read -r space; do

  case $space in
    1) ICON="1" ;;
    2) ICON="2" ;;
    3) ICON="3" ;;
    4) ICON="4" ;;
    5) ICON="5" ;;
    *) ICON="$space" ;;
  esac

  sketchybar --add space space.$space left \
    --set space.$space \
      space=$space \
      icon="$ICON" \
      icon.font="SF Pro Text:Semibold:11.5" \
      padding_right=2 \
      icon.padding_left=8 \
      icon.padding_right=8 \
      label.drawing=off \
      background.drawing=on \
      background.color=$TRANSPARENT \
      background.height=22 \
      background.corner_radius=0 \
      background.border_width=1 \
      background.border_color=$ACCENT_COLOR \
      icon.color=$ITEM_COLOR_DIM \
      script="$PLUGIN_DIR/spaces.sh" \
      click_script="$YABAI_BIN -m space --focus $space" \
    --subscribe space.$space space_change

  SPACE_ITEMS+=("space.$space")
done < <(printf '%s\n' "$SPACE_JSON" | jq -r '.[].index')

# ─────────────────────────────────────────────
# Group spaces + front app into one visual unit
# ─────────────────────────────────────────────

if ((${#SPACE_ITEMS[@]} > 0)); then
  sketchybar --add bracket spaces_group \
    "${SPACE_ITEMS[@]}" front_app \
    --set spaces_group \
      padding_left=6 \
      padding_right=8 \
      background.drawing=off
fi
