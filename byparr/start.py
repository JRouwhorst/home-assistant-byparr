"""Start Byparr with the options set in Home Assistant."""

import json
import os
import sys

OPTIONS_FILE = "/data/options.json"
BYPARR_ID = 1000  # user and group of the Byparr image

ENV_NAMES = {
    "proxy_server": "PROXY_SERVER",
    "proxy_username": "PROXY_USERNAME",
    "proxy_password": "PROXY_PASSWORD",
    "browser_locale": "BROWSER_LOCALE",
    "browser_timezone": "BROWSER_TIMEZONE",
    "log_level": "LOG_LEVEL",
}


def main() -> None:
    with open(OPTIONS_FILE, encoding="utf-8") as file:
        options = json.load(file)

    # Empty options stay unset, so that Byparr uses its own defaults.
    for option, name in ENV_NAMES.items():
        if options.get(option):
            os.environ[name] = str(options[option])

    if options.get("proxy_server"):
        print("Byparr uses the configured proxy.", flush=True)
    elif options.get("proxy_username") or options.get("proxy_password"):
        sys.exit("Fill in proxy_server too, or clear the proxy username and password.")
    else:
        print("Byparr runs without a proxy.", flush=True)

    os.setgroups([])
    os.setgid(BYPARR_ID)
    os.setuid(BYPARR_ID)
    os.chdir("/app")
    os.execv(sys.executable, [sys.executable, "main.py"])


if __name__ == "__main__":
    main()
