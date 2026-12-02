import unittest

from youtube_chapters import (
    check_chapters,
    format_chapters,
    format_timestamp,
    parse_lines,
    parse_timestamp,
)


class TestTimestamps(unittest.TestCase):
    def test_minutes_seconds(self):
        self.assertEqual(parse_timestamp("0:00"), 0)
        self.assertEqual(parse_timestamp("2:10"), 130)

    def test_hours(self):
        self.assertEqual(parse_timestamp("1:02:03"), 3723)

    def test_bad_timestamp(self):
        with self.assertRaises(ValueError):
            parse_timestamp("2:70")

    def test_format(self):
        self.assertEqual(format_timestamp(0), "0:00")
        self.assertEqual(format_timestamp(130), "2:10")
        self.assertEqual(format_timestamp(3723), "1:02:03")


class TestChapters(unittest.TestCase):
    def test_parse_and_format(self):
        chapters = parse_lines("0:00 Intro\n0:45 Next\n2:10 Last\n")
        self.assertEqual(check_chapters(chapters), [])
        self.assertEqual(
            format_chapters(chapters), "0:00 Intro\n0:45 Next\n2:10 Last"
        )

    def test_too_few_chapters(self):
        chapters = parse_lines("0:00 Intro\n0:45 Next\n")
        self.assertTrue(check_chapters(chapters))

    def test_first_must_be_zero(self):
        chapters = parse_lines("0:05 Intro\n0:45 Next\n2:10 Last\n")
        self.assertTrue(check_chapters(chapters))

    def test_gap_too_small(self):
        chapters = parse_lines("0:00 Intro\n0:05 Next\n2:10 Last\n")
        self.assertTrue(check_chapters(chapters))


if __name__ == "__main__":
    unittest.main()
