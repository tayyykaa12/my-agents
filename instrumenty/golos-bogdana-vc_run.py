# Озвучка голосом Богдана (з його згоди, підтвердженої директором). Водяний знак ІІ увімкнено.
import sys
sys.path.insert(0, sys.argv[1])
from openvoice.api import ToneColorConverter
d = sys.argv[2]
c = ToneColorConverter(d + '/converter/config.json', device='cpu')  # водяний знак увімкнений за замовчуванням
c.load_ckpt(d + '/converter/checkpoint.pth')
tgt = c.extract_se([sys.argv[3]])
for src, out in zip(sys.argv[4::2], sys.argv[5::2]):
    se = c.extract_se([src])
    c.convert(audio_src_path=src, src_se=se, tgt_se=tgt, output_path=out, tau=0.3, message="@MyShell")
    print('ok', out)
