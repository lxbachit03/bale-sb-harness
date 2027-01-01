#!/usr/bin/env bash
# SessionStart: prepare Motion Studio for this session (#247). Finds the skill through the project
# folder, so shared settings hold no machine path. Does nothing when the skill is not installed.
skill="${CLAUDE_PROJECT_DIR:-.}/.claude/skills/motion-studio"
[ -n "${CLAUDE_ENV_FILE:-}" ] && [ -f "$skill/scripts/session-env.sh" ] || exit 0
bash "$skill/scripts/session-env.sh"
skill="$(cd "$skill" && { pwd -W 2>/dev/null || pwd -P; })"
for file in "$skill"/node_modules/ffmpeg-static/ffmpeg "$skill"/node_modules/ffmpeg-static/ffmpeg.exe; do
  [ -f "$file" ] && ffmpeg="$file"
done
for file in "$skill"/node_modules/@ffprobe-installer/*/ffprobe "$skill"/node_modules/@ffprobe-installer/*/ffprobe.exe; do
  [ -f "$file" ] && ffprobe="$file"
done
{
  [ -n "${ffmpeg:-}" ] && printf 'export HYPERFRAMES_FFMPEG_PATH=%q\n' "$ffmpeg"
  [ -n "${ffprobe:-}" ] && printf 'export HYPERFRAMES_FFPROBE_PATH=%q\n' "$ffprobe"
} >> "$CLAUDE_ENV_FILE"
exit 0
