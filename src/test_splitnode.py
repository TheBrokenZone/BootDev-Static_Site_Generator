import unittest as ut
from textnode import TextNode, TextType
from splitnode import splitNodesDelimiter, extractMDImages, extractMDLinks, splitNodesImage, splitNodesLink, textToNodes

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

	def test_imageMultupleImages(self):
		node = TextNode("This text has ![one image](https://this.isan.image) and it also has ![another image](https://this.another.image) somewhere in it", TextType.TEXT)
		newNodes = splitNodesImage([node])
		expected = [
			TextNode("This text has ", TextType.TEXT),
			TextNode("one image", TextType.IMAGE, "https://this.isan.image"),
			TextNode(" and it also has ", TextType.TEXT),
			TextNode("another image", TextType.IMAGE, "https://this.another.image"),
			TextNode(" somewhere in it", TextType.TEXT),
		]
		self.assertListEqual(newNodes, expected)

	def test_imageAtEnd(self):
		node = TextNode("This text has ![one image](https://this.isan.image)", TextType.TEXT)
		newNodes = splitNodesImage([node])
		expected = [
			TextNode("This text has ", TextType.TEXT),
			TextNode("one image", TextType.IMAGE, "https://this.isan.image"),
		]
		self.assertListEqual(newNodes, expected)

	def test_imageAtStart(self):
		node = TextNode("![An image](https://this.isan.image) begins this text", TextType.TEXT)
		newNodes = splitNodesImage([node])
		expected = [
			TextNode("An image", TextType.IMAGE, "https://this.isan.image"),
			TextNode(" begins this text", TextType.TEXT),
		]
		self.assertListEqual(newNodes, expected)

	def test_imageNotImage(self):
		node = TextNode("**This is bold text**", TextType.BOLD)
		newNodes = splitNodesImage([node])
		expected = [
			TextNode("**This is bold text**", TextType.BOLD),
		]
		self.assertListEqual(newNodes, expected)

	def test_linkMultipleLinks(self):
		node = TextNode("This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT)
		newNodes = splitNodesLink([node])
		expected = [
			TextNode("This is text with a link ", TextType.TEXT),
			TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
			TextNode(" and ", TextType.TEXT),
			TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
		]
		self.assertListEqual(newNodes, expected)

	def test_allSplits(self):
		words = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
		newNodes = textToNodes(words)
		expected = [
			TextNode("This is ", TextType.TEXT),
			TextNode("text", TextType.BOLD),
			TextNode(" with an ", TextType.TEXT),
			TextNode("italic", TextType.ITALIC),
			TextNode(" word and a ", TextType.TEXT),
			TextNode("code block", TextType.CODE),
			TextNode(" and an ", TextType.TEXT),
			TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
			TextNode(" and a ", TextType.TEXT),
			TextNode("link", TextType.LINK, "https://boot.dev"),
		]
		self.assertListEqual(newNodes, expected)

if __name__ == "__main__":
	ut.main()
