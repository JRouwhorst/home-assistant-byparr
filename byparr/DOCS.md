# Byparr

This app runs [Byparr](https://github.com/ThePhaseless/Byparr), which answers the same requests as FlareSolverr.

## Getting started

1. Do you use a proxy? Enter it on the **Configuration** tab. Put the username and password in their own fields, not in the address.
2. Start the app. Byparr downloads a location database at every start, so it takes a moment to become available.
3. Open `http://<home-assistant-ip>:8192/docs`. If you see an API page, Byparr is running.

## Prowlarr

1. Go to **Settings > Indexers** and add an indexer proxy of the type **FlareSolverr**.
2. Set **Host** to `http://<home-assistant-ip>:8192/` and add a tag, for example `byparr`.
3. Add the same tag to each indexer that needs Byparr, and test the indexer.

## Good to know

- Byparr has no password. Never expose its port to the internet.
- Every request starts a browser. If memory use keeps growing, restart the app.
- Turn on **Watchdog** to restart the app automatically when Byparr stops responding.

See the [README](https://github.com/JRouwhorst/home-assistant-byparr#readme) for all options and troubleshooting.
