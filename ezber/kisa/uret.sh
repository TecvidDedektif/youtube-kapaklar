cd /home/claude/ks
p=$1
python3 ezber.py $p plan && python3 ezber.py $p video
J=$(ffmpeg -hide_banner -nostats -f f32le -ar 48000 -ac 1 -i c/$p.pcm -af loudnorm=I=-20:TP=-3:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i c/${p}_g.mp4 -f f32le -ar 48000 -ac 1 -i c/$p.pcm -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-20:TP=-3:LRA=20:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 -ac 2 -c:a aac -b:a 160k -movflags +faststart -shortest c/$p.mp4
ffmpeg -hide_banner -nostats -i c/$p.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"; ls -la c/$p.mp4; echo BITTI $p
