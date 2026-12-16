import os

HOLIDAY = "National Half-Finished Cup Day: I drank Dana's cold tea at 9:04, washed her cup, and she left tomorrow's cup on my desk."
MAX_CHARS = 140

def main():
    assert HOLIDAY.isascii()
    assert "\n" not in HOLIDAY and "\r" not in HOLIDAY
    assert 0 < len(HOLIDAY) < MAX_CHARS
    try:
        os.makedirs("/output", exist_ok=True)
        destination = "/output/entry.txt"
        with open(destination, "w", encoding="ascii", newline="") as stream:
            stream.write(HOLIDAY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        destination = "output/entry.txt"
        with open(destination, "w", encoding="ascii", newline="") as stream:
            stream.write(HOLIDAY)
    with open(destination, encoding="ascii") as stream:
        assert stream.read() == HOLIDAY
    print(HOLIDAY)
    print(len(HOLIDAY))

if __name__ == "__main__":
    main()
