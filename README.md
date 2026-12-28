[![Actions Status](https://github.com/yuukis/yamanashi-icalendar-updater/workflows/Release%20event.ics/badge.svg)](https://github.com/yuukis/yamanashi-icalendar-updater/actions)

# Yanamashi Tech Events iCalendar Generator

iCalendar generator for tech events in Yamanashi Prefecture.

[日本語版 README は こちら](README-ja.md)

<!-- ABOUT THE PROJECT -->
## About The Project

This is a simple script that generates a calendar of tech events in Yamanashi Prefecture in iCalendar format and uploads it to a public repository.

This script obtains event data from [Yamanashi Developer Hub](https://hub.yamanashi.dev) via API and converts it to iCalendar format.

The iCalendar file is available at the following URL

```
https://calendar.yamanashi.dev/event.ics
```

<!-- GETTING STARTED -->
## Getting Started

### Prerequisites

* Python 3.8 or later 

### Installation

1. Get a personal access token at [GitHub](https://github.com/settings/tokens)
2. Clone the repo
    ```sh
    git clone https://github.com/yuukis/yamanashi-event-icalendar.git
    ```
3. Install dependencies
    ```sh
    pip install -r requirements.txt
    ```
4. Add your application configuration to your .env file in the root of your project.
    ```ini
    GITHUB_TOKEN=YOUR_PERSONAL_ACCESS_TOKEN
    GITHUB_OWNER=YOUR_DESTINATION_REPO_OWNER
    GITHUB_REPO=YOUR_DESTINATION_REPO_NAME
    ```

<!-- USAGE EXAMPLES -->
## Usage

```sh
python main.py
```

## Using it for another region

Fork this repository and edit `config.py`: the API URL, the name and description of the calendar, and the committer name. To set up the API, see [its guide](https://github.com/yuukis/yamanashi-event-api/blob/main/docs/customize.ja.md) (Japanese).

To update the calendar daily with GitHub Actions, you also need to:

- Add the secret `GH_TOKEN` and the variables `GH_OWNER` and `GH_REPO` to the `production` environment
- Change `url` in `.github/workflows/release.yml` to the URL of your calendar

<!-- LICENSE -->
## License

Distributed under the Apache License, Version 2.0. See `LICENSE` for more information.

<!-- CONTACT -->
## Contact

Yuuki Shimizu - [@yuuki_maxio](https://x.com/yuuki_maxio) 

<!-- ACKNOWLEDGEMENTS -->
## Acknowledgements

* [shingen.py](https://shingenpy.connpass.com)
  - python user community in Yamanashi, Japan