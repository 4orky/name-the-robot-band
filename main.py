"""Choose one funny robot-band name and save it to /output/entry.txt.

Bounty: u-motasimfuad-name-the-robot-band-1ffc6a74
Brief: a single line naming a band made of robots, plus a few words
about its hit song. At most 200 characters. Funny on the first read.

Layout of this file:
  * ENTRIES holds fourteen one-liners written by hand. Every one
    carries five small marks, each 0-10, for the five things the
    brief cares about: the name itself is funny; the line makes you
    laugh on the first read; the song line adds a second laugh that
    belongs to the band's name; the band sounds like a band you
    would actually tell a friend about; the line wastes no words.
  * rank() totals the five marks and returns the strongest entry.
    When two entries tie on marks, the shorter line wins.
  * guard() throws out anything that breaks the brief's hard limits
    before anything is written: empty, over 200 characters, spread
    over several lines, or padded with stray spaces.
  * emit() writes the winner to /output/entry.txt, reads the file
    back, and only then prints the line, so stdout and the file can
    never disagree with each other.

One real second draft sits behind the winner. Its first version said
the single "has been number one for three years". The rewrite says
"has topped the charts for three years": chart language is how bands
talk, it is two beats shorter, and the joke — a chart topper nobody
has ever heard — is untouched. The closing "Nobody has heard it
yet." survived both drafts word for word, because the "yet" is the
whole punchline: the song is still loading.
"""

from pathlib import Path

OUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 200

# Each entry: (one line, (name / laugh / song-fit / sounds-real / tightness))
ENTRIES = [
    # 48 marks. The paradox does the work twice: a band named The
    # Buffering, a hit named "Loading…", top of the charts for three
    # years, and nobody has heard a second of it.
    ("The Buffering — hit single 'Loading…' has topped the charts for three years. Nobody has heard it yet.", (10, 10, 10, 9, 9)),
    # 47 marks. The winner's own first draft, kept so the rewrite is a
    # real comparison: "has been number one" says the same thing as
    # "has topped the charts", in plainer language and one beat longer.
    ("The Buffering — hit single 'Loading…' has been number one for three years. Nobody has heard it yet.", (10, 10, 10, 9, 8)),
    # 45 marks. "I Agree" is the button everyone clicks without
    # reading, so the song belongs to the name; "read by nobody" is a
    # true second laugh, and true of every terms page ever written.
    ("The Terms and Conditions — hit single 'I Agree' was streamed 40 million times and read by nobody.", (9, 9, 10, 8, 9)),
    # 44 marks. "Running on 1%" is a song title every phone owner has
    # lived, and the crowd singing the rest is a warm second laugh.
    # The band name is a notch less sharp than the winner's.
    ("The Low Batteries — hit single 'Running on 1%' died before the chorus, but the crowd sang the rest.", (8, 9, 9, 9, 9)),
    # 43 marks. An update nobody asked for, dropping at midnight: the
    # song belongs to the name and the complaint is universal. The
    # laugh is a nod rather than a burst.
    ("The Software Updates — hit single 'Restart Required' dropped at midnight and nobody asked for it.", (8, 8, 9, 9, 9)),
    # 42 marks. "Back to Default" wiping out the band, the tour bus and
    # the whole fan club is a good escalation, but the joke needs a
    # beat longer to land than the winner's paradox.
    ("The Factory Resets — their hit 'Back to Default' erased the band, the tour bus, and the entire fan club.", (8, 9, 9, 8, 8)),
    # 41 marks. A spam subject line as a hit single is a solid premise
    # and "it reached your inbox" is a fitting second laugh, but the
    # band name reads like a job description, not a band.
    ("The Spam Filters — hit single 'You Won a Free Cruise' never reached the charts, but it reached your inbox.", (8, 8, 9, 8, 8)),
    # 39 marks. "Went platinum, but nobody can find a copy" is a clean
    # second laugh. The name leans on the 404 pun, and the brief warns
    # against pun-shaped noise, so it loses marks on the laugh.
    ("404 and the Not Founds — hit single 'Page Not Found' went platinum, but nobody can find a copy.", (7, 8, 9, 7, 8)),
    # 39 marks. "Your Password Must Contain Feelings" is a genuinely
    # funny song title, but the line runs long and the band name is a
    # help-desk department, not a band you would repeat to a friend.
    ("The Password Resets — hit single 'Your Password Must Contain Feelings' locked out the whole band before the first gig.", (8, 8, 9, 7, 7)),
    # 38 marks. "Suck It Up" is the perfect Roomba song, but "ate the
    # red carpet" is a random third beat that does not grow from the
    # premise, and the name is a visual joke, not a band name.
    ("DJ Roomba and the Dust Bunnies — their hit 'Suck It Up' cleaned up at the awards, then ate the red carpet.", (8, 7, 8, 7, 8)),
    # 38 marks. The IT-support catchphrase as a song title is
    # recognisable, but crashing the charts twice is the same joke
    # repeated, not a second laugh, and this is the longest line here.
    ("The Blue Screens — hit single 'Have You Tried Turning It Off and On Again' crashed the charts, then crashed the charts again.", (8, 7, 8, 8, 7)),
    # 38 marks. Clippy nostalgia is real and "It Looks Like You're
    # Trying to Dance" is a good song title, but the band is a
    # trademarked character, not a band that could exist.
    ("Clippy and the Paperclips — hit single 'It Looks Like You're Trying to Dance' has been helping since 1997.", (8, 8, 8, 6, 8)),
    # 37 marks. "The band never checked it" belongs to the name, but
    # the joke is gentle where the winner's is a paradox, and the name
    # reads like a phone setting.
    ("The Unread Notifications — their hit '1,247 Unread Messages' topped the charts, but the band never checked it.", (7, 7, 8, 7, 8)),
]  # end of the fourteen entries


def total_marks(marks):
    """Add the five brief marks carried by one entry."""
    running = 0
    for mark in marks:
        if mark < 0 or mark > 10:
            raise ValueError(f"mark outside 0-10: {mark!r}")
        running += mark
    return running


def guard(line):
    """Throw out a line that breaks the brief's hard limits."""
    if not line:
        raise ValueError("entry is empty")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > CHAR_LIMIT:
        raise ValueError(f"entry is {len(line)} characters, limit is {CHAR_LIMIT}")


def rank(entries):
    """Return the strongest entry: most marks, then shortest."""
    champion = None
    champion_key = None
    for line, marks in entries:
        guard(line)
        key = (total_marks(marks), -len(line))
        if champion_key is None or key > champion_key:
            champion_key = key
            champion = line
    if champion is None:
        raise ValueError("no entries to rank")
    return champion


def emit(line):
    """Write the line, read it back, then print it."""
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(line, encoding="utf-8")
    stored = OUT_PATH.read_text(encoding="utf-8")
    if stored != line:
        raise ValueError("entry.txt does not match the chosen line")
    guard(stored)
    print(line)


def run():
    """Pick the winner and emit it."""
    emit(rank(ENTRIES))


def _is_main():
    return __name__ == "__main__"


if _is_main():
    run()
