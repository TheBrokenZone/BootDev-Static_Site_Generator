from blocknode import markdownToBlocks, blockToBlockType, BlockType
from htmlnode import HTMLNode, LeafNode, ParentNode
from splitnode import textToNodes
from textnode import textToHtmlNode

def markdownToHtmlNode(markdown: str) -> ParentNode:
	mdBlocks = markdownToBlocks(markdown)
	divChildren: list[HTMLNode] = []

	for block in mdBlocks:
		mdType = blockToBlockType(block)
		#Para, head, code, quote, unList, orList
		if (mdType == BlockType.PARAGRAPH):
			divChildren.append(ParentNode("p", textToChildren(block, "para")))
		elif (mdType == BlockType.HEADING):
			headParts = block.split(" ", 1)
			divChildren.append(ParentNode(f"h{len(headParts[0])}", textToChildren(headParts[1])))
		elif (mdType == BlockType.CODE):
			divChildren.append(ParentNode("pre", [LeafNode("code", block[4:-4])]))
		elif (mdType == BlockType.QUOTE):
			divChildren.append(ParentNode("blockquote", textToChildren(block, "quote")))
		elif (mdType == BlockType.UNORDERED_LIST):
			divChildren.append(ParentNode("ul", textToChildren(block, "list")))
		elif (mdType == BlockType.ORDERED_LIST):
			divChildren.append(ParentNode("ol", textToChildren(block, "list")))

	return ParentNode("div", divChildren)

def textToChildren(text: str, extra: str|None = None) -> list[HTMLNode]:
	childNodes: list[HTMLNode] = []

	if (extra == "list"):
		listEntries = text.split("\n")
		for entry in listEntries:
			segments = entry.split(" ", 1)
			childNodes.append(ParentNode("li", textToChildren(segments[1])))
	elif (extra == "para"):
		oneLine = text.replace("\n", " ")
		nodes = textToNodes(oneLine)
		for node in nodes:
			childNodes.append(textToHtmlNode(node))
	elif (extra == "quote"):    #Maybe at some point, I will want to go back and replace newlines with spaces. Not now.
		lines = text.split("\n")
		fixedList = []
		for line in lines:
			fixedList.append(line[1:].lstrip())
		fixed = "\n".join(fixedList)
		nodes = textToNodes(fixed)
		for node in nodes:
			childNodes.append(textToHtmlNode(node))
	else:
		nodes = textToNodes(text)
		for node in nodes:
			childNodes.append(textToHtmlNode(node))

	return childNodes
