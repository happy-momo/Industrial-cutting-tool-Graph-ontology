"""Single source of truth for the pilot Neo4j connection.

Defaults match the pilot Docker setup (pilot/run_neo4j.sh). Override without
touching code:

    NEO4J_BOLT_URI    bolt URI   (default bolt://localhost:7689)
    NEO4J_USER        username   (default neo4j)
    NEO4J_PASSWORD    password   (default pilotsecret)

Host port remapping for the Docker container lives in run_neo4j.sh
(NEO4J_HTTP_PORT / NEO4J_BOLT_PORT environment variables).
"""
from __future__ import annotations

import os

BOLT_URI = os.environ.get("NEO4J_BOLT_URI", "bolt://localhost:7689")
USER = os.environ.get("NEO4J_USER", "neo4j")
PASSWORD = os.environ.get("NEO4J_PASSWORD", "pilotsecret")
AUTH = (USER, PASSWORD)
