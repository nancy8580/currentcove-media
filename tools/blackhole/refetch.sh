for r in 1 2 3 4 5 6; do
for kv in "mon|File:Black Hole Monument.jpg" "old|File:Holwell Monument and Writers Buildings.jpeg" "plas|File:The battle of Plassey, June 23, 1757.jpg"; do k=${kv%%|*}; [ -s media/$k.jpg ] && continue; timeout 100 python3 fetch.py "$k" "${kv#*|}" 960; done; sleep 20; done
