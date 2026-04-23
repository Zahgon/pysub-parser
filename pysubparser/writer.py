from typing import Iterable

from pysubparser.classes.exceptions import InvalidSubtitleTypeError
from pysubparser.classes.subtitle import Subtitle
from pysubparser.writers import srt

WRITERS = {
    "srt": srt.write,
}


def write(subtitles: Iterable[Subtitle], path: str, subtitle_type: str = None):
    pass
