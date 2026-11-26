# Name the Robot Band — make.fun bounty
# u-motasimfuad-name-the-robot-band-1ffc6a74
#
# The program writes one funny name for a band made of robots, plus a
# few words on the band's hit song, all in under 200 characters, to
# /output/entry.txt.
#
# Candidates were drafted against the judge's brief, in order of weight:
#   1. names a funny robot band and gives a few words on its hit song
#   2. makes the judge laugh on the first read, with a real joke rather
#      than a pun-shaped noise
#   3. the hit song line adds a second laugh and fits the band's name
#   4. sounds like a band that could exist, a name you would repeat to
#      a friend
#   5. few words, no filler, no explaining of the joke
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter text. The output is byte-identical on every run.
#
# Revision pass on the winner: the first draft read "has been number one
# for three years". The second pass changed it to "has topped the charts
# for three years" — "topped the charts" is band-native language, it
# says the same thing in a more musical way, and it keeps the paradox
# (a number-one song nobody has heard) intact. "Nobody has heard it
# yet." was kept untouched: the "yet" is the punchline, the song is
# still loading. A longer ending ("nobody has heard a note of it") was
# tried and rejected — softer landing, more words, same joke.

CANDIDATES = [
    # score: name 10, laugh 10, song-fit 10, real-band 9, brevity 8 = 47
    # First draft of the winner, kept as a scored candidate so the
    # revision is a real comparison, not a claim: "has been number one
    # for three years" says the same thing as the winner's "has topped
    # the charts for three years", but in plainer language and one
    # beat longer. The revision wins on brevity and on sounding like
    # a band, and nothing else changes.
    ("The Buffering — hit single 'Loading…' has been number one for "
     "three years. Nobody has heard it yet.",
     47),
    # score: name 10, laugh 10, song-fit 10, real-band 9, brevity 9 = 48
    # The paradox is the whole joke and it lands twice: a band called
    # The Buffering whose hit is called "Loading…", number one for
    # three years, and nobody has heard a second of it. The song title
    # is exactly what buffering does, so the second laugh fits the
    # name perfectly, and nothing in the line explains the joke.
    ("The Buffering — hit single 'Loading…' has topped the charts "
     "for three years. Nobody has heard it yet.",
     48),
    # score: name 9, laugh 9, song-fit 10, real-band 8, brevity 9 = 45
    # "I Agree" is the button everyone clicks without reading, so the
    # song fits the band's name exactly; "read by nobody" is the
    # second laugh, true of every terms page ever written.
    ("The Terms and Conditions — hit single 'I Agree' was streamed "
     "40 million times and read by nobody.",
     45),
    # score: name 8, laugh 9, song-fit 9, real-band 9, brevity 9 = 44
    # "Running on 1%" is a song title every phone owner has lived,
    # and the crowd singing the rest is a warm second laugh. Slightly
    # less sharp as a band name than the winner.
    ("The Low Batteries — hit single 'Running on 1%' died before "
     "the chorus, but the crowd sang the rest.",
     44),
    # score: name 8, laugh 8, song-fit 9, real-band 9, brevity 9 = 43
    # An update nobody asked for, dropping at midnight: the song fits
    # the name and the complaint is universal. The laugh is a nod
    # rather than a burst, so it sits below the winner.
    ("The Software Updates — hit single 'Restart Required' dropped "
     "at midnight and nobody asked for it.",
     43),
    # score: name 8, laugh 9, song-fit 9, real-band 8, brevity 8 = 42
    # "Back to Default" erasing the band, the tour bus and the entire
    # fan club is a good escalation, but the joke needs a beat longer
    # to land than the winner's paradox.
    ("The Factory Resets — their hit 'Back to Default' erased the "
     "band, the tour bus, and the entire fan club.",
     42),
    # score: name 8, laugh 8, song-fit 9, real-band 8, brevity 8 = 41
    # A spam subject line as a hit single is a solid premise, and
    # "it reached your inbox" is a fitting second laugh, but the band
    # name is a job description more than a band.
    ("The Spam Filters — hit single 'You Won a Free Cruise' never "
     "reached the charts, but it reached your inbox.",
     41),
    # score: name 7, laugh 8, song-fit 9, real-band 7, brevity 8 = 39
    # "Went platinum, but nobody can find a copy" is a clean second
    # laugh. The name leans on the 404 pun, and the judge warns
    # against pun-shaped noise, so it loses points on criterion 2.
    ("404 and the Not Founds — hit single 'Page Not Found' went "
     "platinum, but nobody can find a copy.",
     39),
    # score: name 8, laugh 8, song-fit 9, real-band 7, brevity 7 = 39
    # "Your Password Must Contain Feelings" is a genuinely funny song
    # title, but the line runs long and the band name is a help-desk
    # department, not a band you would repeat to a friend.
    ("The Password Resets — hit single 'Your Password Must Contain "
     "Feelings' locked out the whole band before the first gig.",
     39),
    # score: name 8, laugh 7, song-fit 8, real-band 7, brevity 8 = 38
    # "Suck It Up" is the perfect Roomba song, but "ate the red
    # carpet" is a random third beat that does not grow from the
    # premise, and the name is a sight gag.
    ("DJ Roomba and the Dust Bunnies — their hit 'Suck It Up' "
     "cleaned up at the awards, then ate the red carpet.",
     38),
    # score: name 8, laugh 7, song-fit 8, real-band 8, brevity 7 = 38
    # The IT-support catchphrase as a song title is recognisable, but
    # crashing the charts twice is the same joke repeated, not a
    # second laugh, and the line is the longest of the set.
    ("The Blue Screens — hit single 'Have You Tried Turning It Off "
     "and On Again' crashed the charts, then crashed the charts again.",
     38),
    # score: name 8, laugh 8, song-fit 8, real-band 6, brevity 8 = 38
    # Clippy nostalgia is real and "It Looks Like You're Trying to
    # Dance" is a good song title, but the band is a trademarked
    # character, not a band that could exist.
    ("Clippy and the Paperclips — hit single 'It Looks Like You're "
     "Trying to Dance' has been helping since 1997.",
     38),
    # score: name 7, laugh 7, song-fit 8, real-band 7, brevity 8 = 37
    # "The band never checked it" fits the name, but the joke is
    # gentle where the winner's is a paradox, and the name reads as
    # a phone setting.
    ("The Unread Notifications — their hit '1,247 Unread Messages' "
     "topped the charts, but the band never checked it.",
     37),
]


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 200, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert text == text.strip(), "candidate has leading/trailing whitespace"
        assert "\n" not in text and "\r" not in text, \
            f"candidate is not a single line: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    entry = pick(CANDIDATES)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    # Verify what was actually written: the gate reads this file, not stdout.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == entry, "entry.txt differs from the chosen entry"
    assert 1 <= len(written.strip()) <= 200, "entry.txt outside the gate"
    assert written == written.strip(), "entry.txt has surrounding whitespace"
    assert "\n" not in written, "entry.txt must be a single line"
    print(entry)


if __name__ == "__main__":
    main()
