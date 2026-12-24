import unittest as ut
from textnode import TextNode, TextType, textToHtmlNode
from htmlnode import LeafNode

class TestTextNode(ut.TestCase):
	def test_eq(self):
		node = TextNode("This is a text node", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.BOLD)
		self.assertEqual(node, node2)
	def test_notEq(self):
		nodeItalic = TextNode("This is a text node", TextType.ITALIC)
		nodeBold = TextNode("This is a text node", TextType.BOLD)
		self.assertNotEqual(nodeItalic, nodeBold)

	def test_urlNotEq(self):
		nodeUrl = TextNode("This is a text node", TextType.TEXT, "https://www.boot.dev")
		nodeNoUrl = TextNode("This is a text node", TextType.TEXT)
		self.assertNotEqual(nodeUrl, nodeNoUrl)

	def test_convText(self):
		node = TextNode("This is a text node", TextType.TEXT)
		htmlNode = textToHtmlNode(node)
		self.assertEqual(htmlNode.tag, None)
		self.assertEqual(htmlNode.value, "This is a text node")

	def test_convBold(self):
		node = TextNode("This is a bold node", TextType.BOLD)
		htmlNode = textToHtmlNode(node)
		self.assertEqual(htmlNode.tag, "b")
		self.assertEqual(htmlNode.value, "This is a bold node")

	def test_convItal(self):
		node = TextNode("This is an italic node", TextType.ITALIC)
		htmlNode = textToHtmlNode(node)
		self.assertEqual(htmlNode.tag, "i")
		self.assertEqual(htmlNode.value, "This is an italic node")

	def test_convCode(self):
		node = TextNode("This is a code node", TextType.CODE)
		htmlNode = textToHtmlNode(node)
		self.assertEqual(htmlNode.tag, "code")
		self.assertEqual(htmlNode.value, "This is a code node")

	def test_convLink(self):
		node = TextNode("This is a link node", TextType.LINK, "https://www.boot.dev")
		htmlNode = textToHtmlNode(node)
		self.assertEqual(htmlNode.toHtml(), '<a href="https://www.boot.dev">This is a link node</a>')

	def test_convImage(self):
		node = TextNode("This is an image node", TextType.IMAGE, "https://www.boot.dev")
		htmlNode = textToHtmlNode(node)
		self.assertEqual(htmlNode.value, "")
		self.assertEqual(htmlNode.tag, "img")
		self.assertEqual(htmlNode.props, {"src":"https://www.boot.dev", "alt":"This is an image node",})


if __name__ == "__main__":
	ut.main()
