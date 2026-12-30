import unittest as ut
from generatepage import extractTitle

class TestGeneratePage(ut.TestCase):
	def test_titleEq(self):
		mdText = """
# Hello
"""
		title = extractTitle(mdText)
		expected = "Hello"
		self.assertEqual(title, expected)

	def test_titleNotEq(self):
		mdText = """
There once was a ship
That put to sea

And the name of
that ship was

# The Billy of Tea    

"""
		title = extractTitle(mdText)
		notExpected = "There once was a ship"
		self.assertNotEqual(title, notExpected)

	def test_titleMultiH1(self):
		mdText = """
There once was a ship
# That put to sea

And the name of
that ship was

# The Billy of Tea
"""
		title = extractTitle(mdText)
		expected = "The Billy of Tea"
		self.assertEqual(title, expected)


if __name__ == "__main__":
	ut.main()
