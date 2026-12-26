import unittest

from src.filters import TextFilter


class ShortTranscriptionTests(unittest.TestCase):
    """A one-word dictation of two characters is dropped as noise, but a number is
    something the user said on purpose: '42' came back empty."""

    def setUp(self):
        self.filter = TextFilter()

    def test_a_short_number_survives(self):
        self.assertEqual(self.filter.apply_all("42"), "42")

    def test_a_short_price_survives(self):
        self.assertEqual(self.filter.apply_all("$5"), "$5")

    def test_a_short_common_word_survives(self):
        self.assertEqual(self.filter.apply_all("ok"), "Ok")

    def test_a_short_noise_phrase_is_still_dropped(self):
        self.assertEqual(self.filter.apply_all("mm"), "")


class NonSpeechGroupTests(unittest.TestCase):
    """Whisper writes a non-speech sound in brackets. Everything else in brackets is
    the user's own words and has to stay: '(415)' is half a phone number."""

    def setUp(self):
        self.filter = TextFilter()

    def test_a_parenthesised_phone_area_code_survives(self):
        self.assertEqual(
            self.filter.apply_all("call me at (415) 555-0132"),
            "Call me at (415) 555-0132",
        )

    def test_a_parenthesised_name_survives(self):
        self.assertEqual(
            self.filter.apply_all("notes (with Sam) attached"),
            "Notes (with Sam) attached",
        )

    def test_a_bracketed_word_survives(self):
        self.assertEqual(
            self.filter.apply_all("[sic] it was there"), "[sic] it was there"
        )

    def test_a_mid_sentence_sound_is_removed(self):
        self.assertEqual(
            self.filter.apply_all("that was funny (laughs) I think"),
            "That was funny I think",
        )

    def test_a_mid_sentence_music_tag_is_removed(self):
        self.assertEqual(
            self.filter.apply_all("wait [Music] what happened"),
            "Wait what happened",
        )

    def test_an_empty_pair_is_removed(self):
        self.assertEqual(self.filter.apply_all("done () already"), "Done already")


if __name__ == "__main__":
    unittest.main()
