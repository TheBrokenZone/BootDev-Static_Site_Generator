from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
	TEXT = "'text'"
	BOLD = "**bold text**"
	ITALIC = "_italic text_"
	CODE = "`code text`"
	LINK = "[anchor text](url)"
	IMAGE = "![alt text](url)"

class TextNode():
	def __init__(self, text:str, textType:TextType, url:str|None = None) -> None:
		self.text = text
		self.textType = textType
		self.url = url

	def __eq__(self, other:"TextNode") -> bool:
		if (self.text != other.text):
			return False
		if (self.textType != other.textType):
			return False
		if (self.url != other.url):
			return False

		return True

	def __repr__(self) -> str:
		return (f"TextNode({self.text}, {self.textType.value}, {self.url})")

def textToHtmlNode(node:TextNode) -> LeafNode:
	if (node.textType not in TextType):
		raise Exception("Error: TextNode's type is not compatable")
	match node.textType:    #Tag, Value:Required, Properties
		case TextType.TEXT:
			return LeafNode(None, node.text)
		case TextType.BOLD:
			return LeafNode("b", node.text)
		case TextType.ITALIC:
			return LeafNode("i", node.text)
		case TextType.CODE:
			return LeafNode("code", node.text)
		case TextType.LINK:
			return LeafNode("a", node.text, {"href":node.url,})
		case TextType.IMAGE:
			return LeafNode("img", "", {"src":node.url, "alt":node.text,})
