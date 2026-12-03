import os
LINE = "Bitcoin closes 6 Dec at $55,000. The 11% flush to $53,000 was panic over the NSA/Cloudflare quantum warning, not broken structure; $50,000 held and selling looks exhausted, so a relief bounce toward $55,000 follows. Wrong on a close below $50,000 \u2014 then $47,000 comes fast."
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')
