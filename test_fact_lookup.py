
import unittest
from fact_lookup import fact_lookup


class TestApprovedFactLookup(unittest.TestCase):

    def test_approved_fact_is_returned_with_source(self):
        documents = [
            {
                "content": "Tiger conservation protects wildlife habitats.",
                "source": "approved.pdf",
                "is_verified": True,
                "verification_status": "VERIFIED"
            }
        ]

        result = fact_lookup("Tiger conservation", documents)

        self.assertIn("Tiger conservation", result["answer"])
        self.assertEqual(result["sources"], ["approved.pdf"])

    def test_unapproved_document_is_excluded(self):
        documents = [
            {
                "content": "Tiger conservation protects wildlife habitats.",
                "source": "approved.pdf",
                "is_verified": True,
                "verification_status": "VERIFIED"
            },
            {
                "content": "Tiger conservation protects wildlife habitats.",
                "source": "unapproved.pdf",
                "is_verified": False,
                "verification_status": "PENDING"
            }
        ]

        result = fact_lookup("Tiger conservation", documents)

        self.assertEqual(result["sources"], ["approved.pdf"])
        self.assertNotIn("unapproved.pdf", result["sources"])

    def test_unapproved_only_fact_is_withheld(self):
        documents = [
            {
                "content": "Leopards live in forest habitats.",
                "source": "unapproved.pdf",
                "is_verified": False,
                "verification_status": "PENDING"
            }
        ]

        result = fact_lookup("Leopards", documents)

        self.assertEqual(result["sources"], [])
        self.assertEqual(
            result["answer"],
            "No matching information found in approved documents."
        )

    def test_unsupported_fact_is_not_returned(self):
        documents = [
            {
                "content": "Tiger conservation protects wildlife habitats.",
                "source": "approved.pdf",
                "is_verified": True,
                "verification_status": "VERIFIED"
            }
        ]

        result = fact_lookup("Tiger population is 5000", documents)

        self.assertEqual(result["sources"], [])
        self.assertEqual(
            result["answer"],
            "No matching information found in approved documents."
        )

    def test_unverified_document_is_excluded(self):
        documents = [
            {
                "content": "Elephants live in forests.",
                "source": "unverified.pdf",
                "is_verified": True,
                "verification_status": "PENDING"
            }
        ]

        result = fact_lookup("Elephants", documents)

        self.assertEqual(result["sources"], [])

    def test_empty_query(self):
        result = fact_lookup("", [])

        self.assertEqual(result["sources"], [])
        self.assertEqual(result["answer"], "Please enter a search query.")


if __name__ == "__main__":
    unittest.main()
