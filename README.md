Centralized logging demo using Loki + Promtail + Grafana

Overview
- Run a small stack: Grafana, Loki, Promtail, and a sample app.
- Containers are configured to use the `json-file` logging driver so Promtail can read container log files.

Run

Use Docker Compose (Compose V2) from the workspace root:

```bash
# Build and start the stack and 10 app containers
docker compose up -d --build
# scale the app to 10 containers
docker compose up -d --scale app=10
```

Notes:
- If your `docker compose` supports `--scale` you can combine the commands; otherwise run the scale command separately.
- On Docker Desktop (WSL2) the host's Docker daemon exposes `/var/lib/docker/containers` inside the VM; Promtail reads from that path.

Access Grafana
- URL: http://localhost:3000
- Login: `admin` / `admin` (password set in compose)

Search logs
- In Grafana, go to Explore and choose the Loki datasource.
- Example queries:
  - `{job="docker"}` — show all docker-scraped logs
  - `{job="docker"} |= "message"` — show lines containing "message"
  - `{job="docker"} |= "error"` — filter for error lines

Daemon-level logging driver (optional)
- To set the default logging driver for all containers, update `/etc/docker/daemon.json` with:

```json
{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3"
  }
}
```

Troubleshooting
- If Promtail shows no logs, ensure it can access the Docker host path `/var/lib/docker/containers` (Linux) or the WSL2 VM path for Docker Desktop.
- Verify container logs exist: `docker inspect --format='{{.LogPath}}' <container>` then `tail -n 50 /var/lib/docker/containers/<id>/<id>-json.log`.

