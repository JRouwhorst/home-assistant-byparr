# The version here decides which Byparr runs. Raise "version" in config.yaml too.
FROM ghcr.io/thephaseless/byparr:3.1.1

# Supervisor makes /data/options.json readable for root only. start.py reads it
# and then continues as the unprivileged user that Byparr normally runs as.
USER root

COPY start.py /ha/start.py

# Byparr's own /health opens a browser. This only checks that the server answers.
HEALTHCHECK --interval=60s --timeout=10s --start-period=10m --retries=3 \
    CMD curl -fsS -o /dev/null "http://127.0.0.1:${PORT}/docs" || exit 1

ENTRYPOINT ["tini", "-s", "--", "/app/.venv/bin/python", "/ha/start.py"]

LABEL \
    org.opencontainers.image.title="Home Assistant App: Byparr" \
    org.opencontainers.image.description="Runs Byparr as a Home Assistant app" \
    org.opencontainers.image.source="https://github.com/JRouwhorst/home-assistant-byparr"
