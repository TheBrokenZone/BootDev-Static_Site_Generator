import unittest as ut
from textnode import TextNode, TextType
from splitnode import splitNodesDelimiter, extractMDImages, extractMDLinks

class TestSplitNode(ut.TestCase):
	def test_alreadySubtype(self):
		node = TextNode("`This is a code block`", TextType.CODE)
		self.assertEqual(splitNodesDelimiter([node], "`", TextType.CODE), [node])

	def test_multipleAlready(self):
		nodeBold = TextNode("**This is already bold**", TextType.BOLD)
		nodeItal = TextNode("_This is already italic_", TextType.ITALIC)
		newNodes = splitNodesDelimiter([nodeBold, nodeItal], "**", TextType.BOLD)
		self.assertEqual(newNodes, [nodeBold, nodeItal])

	def test_badDelimiter(self):
		nodeBold = TextNode("**This is already bold**", TextType.BOLD)
		self.assertRaises(Exception, splitNodesDelimiter([nodeBold], "`", TextType.CODE))

	def test_codeInText(self):
		node = TextNode("This text contains a `code block`.", TextType.TEXT)
		newNodes = splitNodesDelimiter([node], "`", TextType.CODE)
		expected = [
			TextNode("This text contains a ", TextType.TEXT),
			TextNode("code block", TextType.CODE),
			TextNode(".", TextType.TEXT),
		]
		self.assertEqual(newNodes, expected)

	def test_boldInText(self):
		node = TextNode("This text contains a **bolded** section", TextType.TEXT)
		newNodes = splitNodesDelimiter([node], "**", TextType.BOLD)
		expected = [
			TextNode("This text contains a ", TextType.TEXT),
			TextNode("bolded", TextType.BOLD),
			TextNode(" section", TextType.TEXT),
		]
		self.assertEqual(newNodes, expected)

	def test_extractImage(self):
		imageData = extractMDImages("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and ![another image](https://i.imgur.com/aKaOqIh.gif)")
		expected = [
			("image", "https://i.imgur.com/zjjcJKZ.png"),
			("another image", "https://i.imgur.com/aKaOqIh.gif"),
		]
		self.assertListEqual(imageData, expected)

	def test_extractLink(self):
		linkData = extractMDLinks("This is text with a link [to boot dev](https://www.boot.dev)")
		expected = [
			("to boot dev", "https://www.boot.dev")
		]
		self.assertListEqual(linkData, expected)


if __name__ == "__main__":
	ut.main()
