import os
import datetime
from dotenv import load_dotenv
import config
from request import YamanashiEventRequest
from ical import ICalendarWriter
from github import GitHubUploader

load_dotenv()


def main(ics_file="event.ics"):
    now = datetime.datetime.now()
    from_year = now.year - 2
    from_month = now.month
    to_year = now.year + 1
    to_month = now.month
    events = YamanashiEventRequest(from_year, from_month, to_year,
                                   to_month).get_events()

    ICalendarWriter(
        events,
        name=config.CALENDAR_NAME,
        description=config.CALENDAR_DESCRIPTION
    ).write(ics_file)

    GitHubUploader(
        token=os.getenv("GITHUB_TOKEN"),
        owner=os.getenv("GITHUB_OWNER"),
        repo=os.getenv("GITHUB_REPO")
    ).upload(ics_file)


if __name__ == "__main__":
    main()
