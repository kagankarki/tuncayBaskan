S="C:/Users/hp/AppData/Local/Temp/claude/s/084963443456/scratchpad"
"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --factory-startup -P blender/$1 -- "$S" "${@:2}" > "$S/blender.log" 2>&1; grep -n "Error\|Traceback\|line " "$S/blender.log" | head
