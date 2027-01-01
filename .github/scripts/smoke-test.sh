#!/usr/bin/env bash
# Starts the image the way Home Assistant does and opens one page through Byparr.
set -euo pipefail
image=$1
data=$(mktemp -d)
echo '{"log_level": "INFO"}' > "$data/options.json"
sudo chown root:root "$data/options.json"
sudo chmod 600 "$data/options.json"

docker run -d --name byparr-smoke --tmpfs /tmp --tmpfs /dev/shm \
  -p 127.0.0.1:8192:8191 -v "$data:/data" "$image" > /dev/null
trap 'docker logs byparr-smoke; docker rm -f byparr-smoke > /dev/null' EXIT

for _ in $(seq 60); do
  curl -fsS -o /dev/null http://127.0.0.1:8192/docs 2> /dev/null && break
  sleep 3
done

test "$(docker exec byparr-smoke sh -c 'pgrep -u 1000 -f main.py | wc -l')" -ge 1

curl -fsS -m 90 -H 'Content-Type: application/json' \
  -d '{"cmd": "request.get", "url": "https://example.com/", "maxTimeout": 60000}' \
  http://127.0.0.1:8192/v1 | jq -e '.solution.status == 200 and (.solution.response | contains("Example Domain"))'
