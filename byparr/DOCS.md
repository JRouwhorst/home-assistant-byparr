# Byparr

This app runs [Byparr](https://github.com/ThePhaseless/Byparr), which answers the same requests as FlareSolverr. Byparr cannot get past every check, and a site can still refuse a request. Use it only where you are allowed to.

## Getting started

1. Do you use a proxy? Enter it on the **Configuration** tab and save.
2. Start the app. Byparr downloads a location database of about 120 MB at every start, so it takes a moment to become available.
3. Open `http://HOME-ASSISTANT-IP:8192/docs`. If you see an API page, Byparr is running.
4. Turn on **Watchdog** to restart the app automatically when Byparr stops responding.

**Never expose the port to the internet.** Byparr has no password. Anyone who can reach the port can use it to open pages, including pages inside your network.

## Connect Prowlarr

1. Go to **Settings > Indexers** and add an indexer proxy of the type **FlareSolverr**.
2. Set **Host** to `http://HOME-ASSISTANT-IP:8192/`.
3. Give the proxy a tag, for example `byparr`.
4. Add the same tag to each indexer that needs Byparr, and test the indexer.

Prowlarr tries the site directly first and only calls Byparr when it gets a Cloudflare or DDoS-Guard check. It is normal that a working indexer does not show up in the Byparr log.

## Options

| Option | Description |
|---|---|
| `proxy_server` | Outgoing proxy, for example `http://192.168.1.10:8888`. Leave empty if you do not use one. Do not put the username or password in the address. |
| `proxy_username` | Username for the proxy. |
| `proxy_password` | Password for the proxy. |
| `browser_locale` | Browser language, for example `en-US`. Chosen automatically when empty. |
| `browser_timezone` | Browser time zone, for example `Europe/Amsterdam`. Chosen automatically when empty. |
| `log_level` | `DEBUG`, `INFO`, `WARNING` or `ERROR`. The default is `INFO`. |

Home Assistant may hide empty options. Turn on **Show unused optional configuration options** to see them. You can change the port under **Network** on the same tab.

## Switching from a Docker or Portainer container

1. Install and configure the app, but do not start it yet.
2. Stop the old container. Two programs cannot use the same port.
3. Start the app and test your indexers in Prowlarr.
4. Remove the old container only after everything works.

The **Unsupported software** message should go away once no containers from outside Home Assistant are running. Restart Home Assistant if it stays.

## Troubleshooting

| Issue | What to check |
|---|---|
| The app stops right after starting | Open the **Log** tab. A proxy username or password without a `proxy_server` is not accepted. |
| The port is already in use | Stop the other program, or choose another port under **Network**. Use the new port in Prowlarr too. |
| Every request fails when you use a proxy | Check that the proxy is running and the login details are right. Byparr looks up its public IP address through the proxy before it opens a page. |
| One site keeps failing | The cause is probably in Byparr or the site. See the [Byparr issues](https://github.com/ThePhaseless/Byparr/issues). |
| Memory use keeps growing | Every request starts a browser. Restart the app. |
| Backups became much larger | Version 3.1.1-1 was built on your own system and included in backups. Update to 3.1.1-2 or later. |

Remove passwords and addresses from a log before you [report an issue](https://github.com/JRouwhorst/home-assistant-byparr/issues).
