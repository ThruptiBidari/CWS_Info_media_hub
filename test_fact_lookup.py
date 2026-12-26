import unittest
from fact_lookup import fact_lookup


class TestApprovedFactLookup(unittest.TestCase):

    def test_only_approved_documents_are_returned(self):
        documents = [
            {
                "content": "Tiger conservation protects wildlife habitats",
                "source": "approved.pdf",
                "is_verified": True,
                "verification_status": "VERIFIED"
            },
            {
                "content": "Tiger conservation increases tourism",
                "source": "unapproved.pdf",
                "is_verified": False,
                "verification_status": "PENDING"
            }
        ]

        result = fact_lookup("Tiger conservation", documents)

        self.assertEqual(result["sources"], ["approved.pdf"])
        self.assertNotIn("unapproved.pdf", result["sources"])

    def test_no_approved_documents_returns_fallback(self):
        documents = [
            {
                "content": "Tiger conservation increases tourism",
                "source": "unapproved.pdf",
                "is_verified": False,
                "verification_status": "PENDING"
            }
        ]

        result = fact_lookup("Tiger conservation", documents)

        self.assertEqual(result["sources"], [])
        self.assertIn("No matching information", result["answer"])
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

        self.assertEqual(
            result["answer"],
            "No matching information found in approved documents."
        )
        self.assertEqual(result["sources"], [])

if __name__ == "__main__":
    unittest.main()