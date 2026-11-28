import unittest

from deal_filters import (
    get_game_deals,
    is_special_edition,
    is_suspicious_game
)


class TestGetGameDeals(unittest.TestCase):

    def test_only_games_are_returned(self):

        deals = [
            {"id": "1", "type": "game"},
            {"id": "2", "type": "dlc"},
            {"id": "3", "type": "game"},
            {"id": "4", "type": "package"}
        ]

        result = get_game_deals(deals)

        self.assertEqual(len(result), 2)
        self.assertEqual(
            [deal["id"] for deal in result],
            ["1", "3"]
        )

    def test_empty_list_returns_empty_list(self):

        self.assertEqual(get_game_deals([]), [])


class TestSpecialEditions(unittest.TestCase):

    def test_special_editions_are_detected(self):

        titles = [
            "Example Gold Edition",
            "Example Deluxe Edition",
            "Example Ultimate Edition",
            "Example Game of the Year Edition",
            "Example GOTY Edition"
        ]

        for title in titles:
            with self.subTest(title=title):
                self.assertTrue(is_special_edition(title))

    def test_regular_games_are_not_detected(self):

        titles = [
            "Portal 2",
            "Half-Life 2",
            "Metro Exodus",
            "The Witcher 3: Wild Hunt"
        ]

        for title in titles:
            with self.subTest(title=title):
                self.assertFalse(is_special_edition(title))


class TestSuspiciousGames(unittest.TestCase):

    def create_deal(
        self,
        current_price=10,
        regular_price=40,
        discount=75,
        history_low=9
    ):

        return {
            "title": "Test Game",
            "deal": {
                "price": {"amount": current_price},
                "regular": {"amount": regular_price},
                "cut": discount,
                "historyLow": {"amount": history_low}
            }
        }

    def test_normal_game_is_not_suspicious(self):

        deal = self.create_deal()

        metadata = {
            "genres": ["Action", "Adventure"]
        }

        reviews = {
            "total_reviews": 5000,
            "positive_percentage": 95
        }

        self.assertFalse(
            is_suspicious_game(deal, metadata, reviews)
        )

    def test_multiple_suspicious_signals_are_detected(self):

        deal = self.create_deal(
            current_price=50,
            regular_price=200,
            discount=95,
            history_low=10
        )

        metadata = {
            "genres": [
                "Action",
                "Adventure",
                "RPG",
                "Strategy",
                "Simulation",
                "Indie",
                "Casual",
                "Sports"
            ]
        }

        reviews = {
            "total_reviews": 100,
            "positive_percentage": 60
        }

        self.assertTrue(
            is_suspicious_game(deal, metadata, reviews)
        )


if __name__ == "__main__":
    unittest.main()
