import unittest as ut
from htmlnode import ParentNode, LeafNode

class TestParentNode(ut.TestCase):
	def test_eq(self):
		node = ParentNode("p", [LeafNode("b", "Bold text"), LeafNode("i", "Italic text"),])
		node2 = ParentNode("p", [LeafNode("b", "Bold text"), LeafNode("i", "Italic text"),])
		self.assertEqual(node, node2)

	def test_notEq(self):
		node = ParentNode("p", [LeafNode("b", "Bold text"), LeafNode("i", "Italic text"),])
		node2 = ParentNode("h1", [LeafNode("a", "Link", {"href": "https://www.boot.dev",}),])
		self.assertNotEqual(node, node2)

	def test_tagsNotEq(self):
		nodePara = ParentNode("p", [LeafNode("b", "Bold text"), LeafNode("i", "Italic text"),])
		nodeHead = ParentNode("h1", [LeafNode("b", "Bold text"), LeafNode("i", "Italic text"),])
		self.assertNotEqual(nodePara, nodeHead)

	def test_childNotEq(self):
		nodeChBold = ParentNode("p", [LeafNode("b", "Bold text"),])
		nodeChItal = ParentNode("p", [LeafNode("i", "Italic text"),])
		self.assertNotEqual(nodeChBold, nodeChItal)

	def test_childSwap(self):
		nodeFore = ParentNode("p", [LeafNode("b", "Bold text"), LeafNode("i", "Italic text"),])
		nodeBack = ParentNode("p", [LeafNode("i", "Italic text"), LeafNode("b", "Bold text"),])
		self.assertNotEqual(nodeFore, nodeBack)

	def test_propsNotEq(self):
		nodeLink = ParentNode("p", [LeafNode("b", "Bold text"), LeafNode("i", "Italic text"),], {"href":"https://www.boot.dev",})
		nodeNoLink = ParentNode("p", [LeafNode("b", "Bold text"), LeafNode("i", "Italic text"),])
		self.assertNotEqual(nodeLink, nodeNoLink)

	def test_grandNotEq(self):
		nodeGraBold = ParentNode("p", [ParentNode("div", [LeafNode("b", "Bold text"),]),])
		nodeGraItal = ParentNode("p", [ParentNode("div", [LeafNode("i", "Italic text"),]),])
		self.assertNotEqual(nodeGraBold, nodeGraItal)

	def test_expectedOutput(self):
		grandchildNode = LeafNode("b", "Bold move there, champ.")
		childNode = ParentNode("div", [grandchildNode], {"href":"https://www.boot.dev"})
		parentNode = ParentNode("p", [childNode])
		self.assertEqual(parentNode.toHtml(), '<p><div href="https://www.boot.dev"><b>Bold move there, champ.</b></div></p>')


if __name__ == "__main__":
	ut.main()
