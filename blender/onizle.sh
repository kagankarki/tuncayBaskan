# Altı sahneden dörder kare, üçerli gruplar hâlinde paralel
S="C:/Users/hp/AppData/Local/Temp/claude/s/084963443456/scratchpad"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
one(){ "$B" -b --factory-startup -P blender/sahneler.py -- "$S" $1 onizle $2 > "$S/$1.log" 2>&1; grep -A8 "Traceback\|Error:" "$S/$1.log" | head -14; }
[[ " $* " == *" ajan "* ]] && one ajan .18,.41,.65,.0 &
[[ " $* " == *" mudur "* ]] && one mudur .0,.42,.55,.8 &
[[ " $* " == *" kaptan "* ]] && one kaptan .0,.25,.5,.75 &
wait
[[ " $* " == *" kasif "* ]] && one kasif .0,.25,.55,.79 &
[[ " $* " == *" model "* ]] && one model .0,.2,.5,.8 &
[[ " $* " == *" kral "* ]] && one kral .1,.31,.57,.85 &
wait
python - "$S" $* <<'P'
import sys,os
from PIL import Image
S=sys.argv[1];A=sys.argv[2:]
W=Image.new('RGB',(1920,384*len(A)))
for r,a in enumerate(A):
  for i in range(4):
    p=f'{S}/on_{a}_{i}.jpg'
    if os.path.exists(p):W.paste(Image.open(p),(480*i,384*r))
W.save(S+'/on.jpg')
P
