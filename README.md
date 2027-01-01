# Byparr for Home Assistant

![Byparr app logo](byparr/logo.png)

[![Donate with PayPal](https://img.shields.io/badge/Donate-PayPal-0070BA?style=flat&logo=paypal)](https://www.paypal.com/donate/?hosted_button_id=3989J24TFEK9Y) [![Donate with Revolut](https://img.shields.io/badge/Donate-Revolut-191C1F?style=flat&logo=revolut)](https://revolut.me/j_rouwhorst)

Run [Byparr](https://github.com/ThePhaseless/Byparr) as a regular **Home Assistant app** (formerly called an add-on) and use it in **Prowlarr** in the same way as FlareSolverr.

[![Add this repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FJRouwhorst%2Fhome-assistant-byparr)

**[Documentation](byparr/DOCS.md)** · **[Changelog](byparr/CHANGELOG.md)** · **[Report an issue](https://github.com/JRouwhorst/home-assistant-byparr/issues)** · **[♡ Support this project](#support-this-project)**

## Why this app exists

Byparr is published as a Docker container. If you run it on Home Assistant OS with a tool such as Portainer, Home Assistant reports **Unsupported system - Unsupported software** and leaves the container out of its backups. This app runs Byparr inside Home Assistant's own app system instead, with the proxy settings on the **Configuration** tab.

## Installation

You need Home Assistant OS on a 64-bit system: `aarch64`, such as a Raspberry Pi 5, or `amd64`. The app is a download of about 1 GB.

1. Click the **Add repository** button above. Or open the app store, choose **⋮ > Repositories** and add `https://github.com/JRouwhorst/home-assistant-byparr`.
2. Install **Byparr**. This can take several minutes.
3. Do you use a proxy? Enter it on the **Configuration** tab.
4. Start the app. In Prowlarr, add a **FlareSolverr** proxy with the host `http://HOME-ASSISTANT-IP:8192/`.

All options, the full Prowlarr steps and troubleshooting are on the **Documentation** tab of the app in Home Assistant. You can also [read them here](byparr/DOCS.md).

> [!NOTE]
> Version 3.1.1-1 has been installed through Home Assistant on a Raspberry Pi 5 (`aarch64`), where it answers test requests from Prowlarr through a proxy. On `amd64` it has only been tested in Docker, outside Home Assistant.

## Support this project

If this app helped you, you can optionally support the project via [PayPal](https://www.paypal.com/donate/?hosted_button_id=3989J24TFEK9Y) or [Revolut](https://revolut.me/j_rouwhorst). Any amount is appreciated. The app and guide remain free for everyone; donations are never required.

## License

The files in this repository are available under the [MIT License](LICENSE). The published app image also contains Byparr, which is licensed under [GPL-3.0](https://github.com/ThePhaseless/Byparr/blob/main/LICENSE). See the [third-party notices](THIRD_PARTY_NOTICES.md). This project is not affiliated with Byparr or Home Assistant.
