# Byparr for Home Assistant

An unofficial Home Assistant app (formerly called an add-on) that runs [Byparr](https://github.com/ThePhaseless/Byparr). Byparr is an alternative to FlareSolverr: it answers the same requests, so you can use it in Prowlarr in the same way.

[![Add this repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FJRouwhorst%2Fhome-assistant-byparr)

## Why this app exists

Byparr is published as a Docker container. On Home Assistant OS you can run it with a tool such as Portainer, but Home Assistant then reports **Unsupported system - Unsupported software**, because the container runs outside its own app system. Such a container is also left out of Home Assistant backups.

This app runs Byparr as a regular Home Assistant app instead:

- Home Assistant starts, stops and backs up the app itself.
- You enter the proxy settings on the **Configuration** tab instead of in a Compose file.
- It uses port 8192 by default, so it can run next to FlareSolverr on port 8191.

## Requirements

- Home Assistant OS with access to the app store
- A 64-bit system: `aarch64` (such as a Raspberry Pi 5) or `amd64`
- Several gigabytes of free storage. The Byparr image alone is a download of about 1 GB.

The app has been tested on `amd64` outside Home Assistant. It has not been confirmed on `aarch64` yet.

## Installation

1. Click the button above, or open the app store in Home Assistant, choose **⋮ > Repositories** and add:

   ```text
   https://github.com/JRouwhorst/home-assistant-byparr
   ```

2. Open **Byparr** in the app store and click **Install**. Home Assistant downloads the official Byparr image and adds a small start script. This can take several minutes.
3. Do you use a proxy? Enter it on the **Configuration** tab and save.
4. Click **Start**. Byparr downloads a location database of about 120 MB at every start, so it takes a moment to become available.
5. Open `http://<home-assistant-ip>:8192/docs`. If you see an API page, Byparr is running.

### Switching from a Docker or Portainer container

Stop the old container before you start the app if both use the same port. Remove it only after the app works. The **Unsupported software** message should go away once no containers from outside Home Assistant are running. Restart Home Assistant if it stays.

## Using it with Prowlarr

1. In Prowlarr, go to **Settings > Indexers** and add an indexer proxy of the type **FlareSolverr**.
2. Set **Host** to `http://<home-assistant-ip>:8192/`.
3. Give the proxy a tag, for example `byparr`.
4. Add the same tag to each indexer that needs Byparr, and test the indexer.

## Options

| Option | Description |
| --- | --- |
| `proxy_server` | Outgoing proxy, for example `http://192.168.1.10:8888`. Leave empty if you do not use one. Do not put the username or password in the address. |
| `proxy_username` | Username for the proxy. |
| `proxy_password` | Password for the proxy. |
| `browser_locale` | Browser language, for example `en-US`. Chosen automatically when empty. |
| `browser_timezone` | Browser time zone, for example `Europe/Amsterdam`. Chosen automatically when empty. |
| `log_level` | `DEBUG`, `INFO`, `WARNING` or `ERROR`. The default is `INFO`. |

Home Assistant may hide empty options. Turn on **Show unused optional configuration options** to see them. You can change the port under **Network** on the same tab.

## Good to know

- **Keep the port private.** Byparr has no password. Anyone who can reach the port can use it to open pages, including pages inside your network. Never expose it to the internet.
- **No guarantees.** Byparr cannot get past every check, and a site can still refuse a request. Use it only where you are allowed to.
- **Memory.** Every request starts a browser. If memory use keeps growing, restart the app.
- **Backups.** Home Assistant builds this app on your own system and includes the result in its backups, which makes them considerably larger.

## Troubleshooting

- **The app stops right after starting:** check the **Log** tab. A proxy username or password without a `proxy_server` is not accepted.
- **The app does not start because the port is in use:** stop the other program, or choose another port under **Network**.
- **Every request fails when you use a proxy:** check that the proxy is running and the login details are right. Byparr looks up its public IP address through the proxy before it opens a page.
- **One site keeps failing:** the cause is probably in Byparr or the site. See the [Byparr issues](https://github.com/ThePhaseless/Byparr/issues).

Remove passwords and addresses from a log before you share it.

## License

The files in this repository are available under the [MIT License](LICENSE). Byparr itself is not included here and is licensed under [GPL-3.0](https://github.com/ThePhaseless/Byparr/blob/main/LICENSE). This project is not affiliated with Byparr or Home Assistant.
