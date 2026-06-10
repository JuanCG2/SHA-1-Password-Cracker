import unittest
from password_cracker import crack_sha1_hash


class CrackSha1HashTests(unittest.TestCase):

    def test_crack_sha1_hash_1(self):
        actual = crack_sha1_hash("b305921a3723cd5d70a375cd21a61e60aabb84ec")
        expected = "sammy123"
        self.assertEqual(actual, expected, "Expected crack_sha1_hash to return 'sammy123'")

    def test_crack_sha1_hash_2(self):
        actual = crack_sha1_hash("c7ab388a5ebefbf4d550652f1eb4d833e5316e3e")
        expected = "abacab"
        self.assertEqual(actual, expected, "Expected crack_sha1_hash to return 'abacab'")

    def test_crack_sha1_hash_3(self):
        actual = crack_sha1_hash("5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8")
        expected = "password"
        self.assertEqual(actual, expected, "Expected crack_sha1_hash to return 'password'")

    def test_crack_sha1_hash_4(self):
        actual = crack_sha1_hash("5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8", False)
        expected = "password"
        self.assertEqual(actual, expected, "Expected crack_sha1_hash to return 'password'")

    def test_crack_sha1_hash_5(self):
        actual = crack_sha1_hash("pbkdf2_not_in_list")
        expected = "PASSWORD NOT IN DATABASE"
        self.assertEqual(actual, expected, "Expected crack_sha1_hash to return 'PASSWORD NOT IN DATABASE'")

    def test_crack_sha1_hash_salted_1(self):
        actual = crack_sha1_hash("53d8b3dc9d39f0184144674e310185e41a87ffd5", True)
        expected = "superman"
        self.assertEqual(actual, expected, "Expected crack_sha1_hash to return 'superman'")

    def test_crack_sha1_hash_salted_2(self):
        actual = crack_sha1_hash("da5a4e8cf89539e66097acd2f8af128acae2f8ae", True)
        expected = "q1w2e3r4t5"
        self.assertEqual(actual, expected, "Expected crack_sha1_hash to return 'q1w2e3r4t5'")

    def test_crack_sha1_hash_salted_3(self):
        actual = crack_sha1_hash("ea3f62d498e3b98557f9f9cd0d905028b3b019e1", True)
        expected = "bubbles1"
        self.assertEqual(actual, expected, "Expected crack_sha1_hash to return 'bubbles1'")


if __name__ == "__main__":
    unittest.main()