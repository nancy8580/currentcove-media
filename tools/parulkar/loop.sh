i=0
while [ $i -lt 40 ]; do i=$((i+1)); while IFS='|' read k n w; do
 [ -s "media/$k.jpg" ] || timeout 50 python3 md5get.py $k "$n" $w
 grep -q "\"$k\"" media/credits.json 2>/dev/null || { cp media/$k.jpg /tmp/$k.bak 2>/dev/null; timeout 25 python3 fetch.py $k "File:$n" 0 2>&1 | tail -1; [ -s media/$k.jpg ] || cp /tmp/$k.bak media/$k.jpg 2>/dev/null; }
 sleep 4; done <<'L'
khana|LANDI KHANA STATION 1932.jpg|960
rail2|KhyberRailway 02.jpg|960
pass1|KhyberPassPakistan.jpg|1280
pass2|Khyber pass.jpeg|960
rail1|KhyberRailway 01.jpg|960
tork|Trucks crossing into Kyber Pakhtunkhwa at Torkham.jpg|1280
pindi|Rawalpindi Railway Station 3.jpg|1280
L
done
