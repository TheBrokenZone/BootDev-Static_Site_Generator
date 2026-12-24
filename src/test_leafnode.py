import unittest as ut
from htmlnode import LeafNode

class TestLeafNode(ut.TestCase):
	def test_eq(self):
		node = LeafNode("p", "Hello, world!")
		node2 = LeafNode("p", value="Hello, world!")
		self.assertEqual(node, node2)

	def test_notEq(self):
		nodeHello = LeafNode("p", "Hello, world!")
		nodeGoodnight = LeafNode("p", "Goodnight, moon!")
		self.assertNotEqual(nodeHello, nodeGoodnight)

	def test_expectedPara(self):
		node = LeafNode("p", "Hello, world!")
		self.assertEqual(node.toHtml(), "<p>Hello, world!</p>")

	def test_expectedLink(self):
		nodeLink = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
		self.assertEqual(nodeLink.toHtml(), '<a href="https://www.google.com">Click me!</a>')


if __name__ == "__main__":
	ut.main()
