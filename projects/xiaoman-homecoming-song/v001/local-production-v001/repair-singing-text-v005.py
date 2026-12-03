"""Cover hallucinated background lettering with original clean wall, feathered at edge."""
from pathlib import Path
from PIL import Image
import subprocess

here=Path(__file__).resolve().parent
ff=Path('C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe')
name='CHV14-WOMAN-SING-VILLAGE'
first=Image.open(here/'runtime/input'/f'{name}-firstframe.png').convert('RGBA')
width,height=first.size
alpha=Image.new('L',(width,height))
pixels=alpha.load()
for y in range(height):
    for x in range(width):
        pixels[x,y]=255 if x<490 else (0 if x>=550 else round(255*(550-x)/60))
first.putalpha(alpha)
overlay=here/'character-runs'/name/'clean-wall-overlay.png'
first.save(overlay)
source=here/'character-runs'/name/'candidate.mp4'
out=here/'character-runs'/name/'candidate-clean.mp4'
subprocess.run([str(ff),'-y','-v','error','-i',str(source),'-loop','1','-i',str(overlay),
    '-filter_complex','[0:v][1:v]overlay=shortest=1:format=auto,format=yuv420p[v]',
    '-map','[v]','-an','-frames:v','124','-r','24','-c:v','libx264','-preset','medium','-crf','18',str(out)],check=True)
print(out)
