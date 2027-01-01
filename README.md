# Byparr for Home Assistant

[![Donate with PayPal](https://img.shields.io/badge/Donate-PayPal-0070BA?style=flat&logo=paypal)](https://www.paypal.com/donate/?hosted_button_id=3989J24TFEK9Y) [![Donate with Revolut](https://img.shields.io/badge/Donate-Revolut-191C1F?style=flat&logo=revolut)](https://revolut.me/j_rouwhorst)

**[Add to Home Assistant](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FJRouwhorst%2Fhome-assistant-byparr)** · **[Report an issue](https://github.com/JRouwhorst/home-assistant-byparr/issues)** · **[♡ Support this project](#support-this-project)**

Run [Byparr](https://github.com/ThePhaseless/Byparr) as a regular **Home Assistant app** (formerly called an add-on) and use it in **Prowlarr** in the same way as FlareSolverr.

**Version:** 3.1.1-1 · **Guide updated:** January 1, 2027 · **Byparr:** 3.1.1

This is an unofficial app. It uses the official Byparr image and adds a small script that passes your Home Assistant settings to Byparr.

## Quick navigation

- **New installation:** start with [A — Install the app](#a--install-the-app).
- **Byparr already runs in Docker or Portainer:** read [Switching from a container](#a4-switching-from-a-docker-or-portainer-container) first.
- **App is running:** continue with [B — Connect Prowlarr](#b--connect-prowlarr).
- **Change a setting:** see [C — Options](#c--options).
- **Something does not work:** see [D — Troubleshooting](#d--troubleshooting).

## Why this app exists

Byparr is published as a Docker container. On Home Assistant OS you can run it with a tool such as Portainer, but Home Assistant then reports **Unsupported system - Unsupported software**, because the container runs outside its own app system. Such a container is also left out of Home Assistant backups.

This app solves that by running Byparr inside the app system:

- Home Assistant starts, stops and backs up the app itself.
- You enter the proxy settings on the **Configuration** tab instead of in a Compose file.
- It uses port 8192 by default, so it can run next to FlareSolverr on port 8191.

## Tested configuration

| Component | Status |
|---|---|
| Byparr | 3.1.1 |
| `amd64` | Start, options and a request through a password-protected proxy tested in Docker, outside Home Assistant, with Byparr built from source |
| `aarch64`, such as a Raspberry Pi 5 | Not confirmed yet |
| Installation through Home Assistant | Not confirmed yet |

## Requirements

- Home Assistant OS with access to the app store.
- A 64-bit `aarch64` or `amd64` system.
- Several gigabytes of free storage. The Byparr image alone is a download of about 1 GB.
- Prowlarr, or another program that supports FlareSolverr.

> [!WARNING]
> **Never expose the Byparr port to the internet.** Byparr has no password. Anyone who can reach the port can use it to open pages, including pages inside your network.

## A — Install the app

### A1. Add the repository

Use the **Add to Home Assistant** link at the top of this page. Or open the app store in Home Assistant, choose **⋮ > Repositories** and add:

```text
https://github.com/JRouwhorst/home-assistant-byparr
```

### A2. Install and configure

1. Open **Byparr** in the app store and click **Install**. This can take several minutes.
2. Do you use a proxy? Enter it on the **Configuration** tab and save. See [C — Options](#c--options).
3. Click **Start**.

Byparr downloads a location database of about 120 MB at every start, so it takes a moment to become available.

### A3. Check that it runs

Open this address, with the IP address of your Home Assistant system:

```text
http://HOME-ASSISTANT-IP:8192/docs
```

If you see an API page, Byparr is running. Turn on **Watchdog** to restart the app automatically when Byparr stops responding.

### A4. Switching from a Docker or Portainer container

1. Install and configure the app, but do not start it yet.
2. Stop the old container. Two programs cannot use the same port.
3. Start the app and test your indexers in Prowlarr.
4. Remove the old container only after everything works.

The **Unsupported software** message should go away once no containers from outside Home Assistant are running. Restart Home Assistant if it stays.

## B — Connect Prowlarr

1. In Prowlarr, go to **Settings > Indexers** and add an indexer proxy of the type **FlareSolverr**.
2. Set **Host** to `http://HOME-ASSISTANT-IP:8192/`.
3. Give the proxy a tag, for example `byparr`.
4. Add the same tag to each indexer that needs Byparr.
5. Test the indexer.

Byparr cannot get past every check, and a site can still refuse a request. Use it only where you are allowed to.

## C — Options

| Option | Description |
|---|---|
| `proxy_server` | Outgoing proxy, for example `http://192.168.1.10:8888`. Leave empty if you do not use one. Do not put the username or password in the address. |
| `proxy_username` | Username for the proxy. |
| `proxy_password` | Password for the proxy. |
| `browser_locale` | Browser language, for example `en-US`. Chosen automatically when empty. |
| `browser_timezone` | Browser time zone, for example `Europe/Amsterdam`. Chosen automatically when empty. |
| `log_level` | `DEBUG`, `INFO`, `WARNING` or `ERROR`. The default is `INFO`. |

Home Assistant may hide empty options. Turn on **Show unused optional configuration options** to see them. You can change the port under **Network** on the same tab.

## D — Troubleshooting

| Issue | What to check |
|---|---|
| The app stops right after starting | Open the **Log** tab. A proxy username or password without a `proxy_server` is not accepted. |
| The port is already in use | Stop the other program, or choose another port under **Network**. Use the new port in Prowlarr too. |
| Every request fails when you use a proxy | Check that the proxy is running and the login details are right. Byparr looks up its public IP address through the proxy before it opens a page. |
| One site keeps failing | The cause is probably in Byparr or the site. See the [Byparr issues](https://github.com/ThePhaseless/Byparr/issues). |
| Memory use keeps growing | Every request starts a browser. Restart the app. |
| Backups became much larger | Home Assistant builds this app on your own system and includes the result in its backups. |

Remove passwords and addresses from a log before you share it.

## License

The files in this repository are available under the [MIT License](LICENSE). Byparr itself is not included here and is licensed under [GPL-3.0](https://github.com/ThePhaseless/Byparr/blob/main/LICENSE). This project is not affiliated with Byparr or Home Assistant.

## Support this project

If this app helped you, you can optionally support the project via [PayPal](https://www.paypal.com/donate/?hosted_button_id=3989J24TFEK9Y) or [Revolut](https://revolut.me/j_rouwhorst). Any amount is appreciated. The app and guide remain free for everyone; donations are never required.
