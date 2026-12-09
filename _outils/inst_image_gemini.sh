#!/bin/bash
# usage: inst.sh slug  -> prend la dernière capture, installe, commit, push
set -e
R=/home/claude/tousprets; S=$1
F=$(ls -t /tmp/claude-tool-results/*/*.jpg | head -1)
mkdir -p $R/_incoming
python3 -c "
from PIL import Image;im=Image.open('$F');w,h=im.size;im.crop((8,6,w-8,h-6)).save('$R/_incoming/$S.jpg',quality=95)"
cd $R && sed -i 's/(ChatGPT)/(IA)/' _outils/installer_images_ia.py && python3 _outils/installer_images_ia.py
python3 -c "
import json;p='$R/_outils/images_ia_a_faire.json';d=json.load(open(p));d=[x for x in d if x['slug']!='$S'];json.dump(d,open(p,'w'),ensure_ascii=False,indent=1);print('reste',len(d))"
git add -A && git commit -qm "Images : guides : illustration $S (Gemini)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_013mzcVtufqBpPEe2QYuan71" && git -c push.negotiate=true push -q origin HEAD 2>&1 | grep -v negotiat || true
