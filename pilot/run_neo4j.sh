#!/usr/bin/env bash
set -euo pipefail
NAME=${NAME:-pilot-neo4j}
# Host ports are configurable so the pilot never fights another local Neo4j:
#   NEO4J_HTTP_PORT (default 7475)   NEO4J_BOLT_PORT (default 7689)
# The pilot modules read the matching bolt URI from pilot/neo4j_config.py
# (override with NEO4J_BOLT_URI / NEO4J_USER / NEO4J_PASSWORD if you changed
# credentials as well).
HTTP_PORT=${NEO4J_HTTP_PORT:-7475}
BOLT_PORT=${NEO4J_BOLT_PORT:-7689}
if ! docker ps -a --format '{{.Names}}' | grep -q "^${NAME}$"; then
  echo "Starting Neo4j 5 community on bolt://localhost:${BOLT_PORT} (user neo4j / pass pilotsecret)"
  docker run -d --name "$NAME" \
    -p 127.0.0.1:${HTTP_PORT}:7474 -p 127.0.0.1:${BOLT_PORT}:7687 \
    -e NEO4J_AUTH=neo4j/pilotsecret \
    neo4j:5-community
else
  echo "Container ${NAME} exists; starting if stopped."
  docker start "$NAME" >/dev/null 2>&1 || true
fi
echo "Waiting for bolt ready..."
for i in $(seq 1 60); do
  if python3 -c "from neo4j import GraphDatabase; GraphDatabase.driver('bolt://localhost:${BOLT_PORT}', auth=('neo4j','pilotsecret')).verify_connectivity()" 2>/dev/null; then
    echo "Neo4j ready."
    exit 0
  fi
  sleep 2
done
echo "Timed out waiting for Neo4j"
exit 1
