import unittest as ut
from htmlnode import HTMLNode

class TestHTMLNode(ut.TestCase):
	def test_eq(self):
		node = HTMLNode("p", "Ain't this great")
		node2 = HTMLNode("p", value="Ain't this great")
		self.assertEqual(node, node2)

	def test_notEq(self):
		nodePara = HTMLNode("p", "Ain't this great")
		nodeLink = HTMLNode("a", "This is a link", props={"href": "https://www.google.com",})
		self.assertNotEqual(nodePara, nodeLink)

	def test_childNotEq(self):
		nodeChild = HTMLNode("h1", "Ain't this great")
		nodeParent = HTMLNode("h1", "Ain't this great", [nodeChild,])
		self.assertNotEqual(nodeChild, nodeParent)

if __name__ == "__main__":
	ut.main()
