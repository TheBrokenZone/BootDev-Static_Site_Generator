from textnode import TextNode, TextType
import re

def splitNodesDelimiter(oldNodes:list[TextNode], delimiter:str, newType:TextType) -> list[TextNode]:
	allNodes: list[TextNode] = []

	for node in oldNodes:
		if (node.textType is not TextType.TEXT):
			allNodes.append(node)
		else:
			nodeWords: list[str] = node.text.split(delimiter)
			if (len(nodeWords) < 3):
				raise Exception("Error: No closing delimiter for this special text type")

			for i in range(len(nodeWords)):
				if (i % 2 == 0):
					allNodes.append(TextNode(nodeWords[i], TextType.TEXT))
				else:
					allNodes.append(TextNode(nodeWords[i], newType))

	return allNodes

#testNode = TextNode("This is text with a **bolded** word in it", TextType.TEXT)
#newNodes = splitNodesDelimiter([testNode], "**", TextType.BOLD)
#for node in newNodes:
	#print(node)

def extractMDImages(text:str) -> list[tuple[str, str]]:
	imageData: list[tuple[str, str]] = []

	mdImagesList: list[str] = re.findall(r"!\[.*?\]\(.*?\)", text)
	for mdImage in mdImagesList:
		altText = re.findall(r"!\[.*?\]", mdImage)
		urlText = re.findall(r"\(.*?\)", mdImage)

		data: tuple[str, str] = (altText[0][2:-1], urlText[0][1:-1])
		imageData.append(data)

	return imageData

#testImageText = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
#print(extractMDImages(testImageText))

def extractMDLinks(text:str) -> list[tuple[str, str]]:
	linkData: list[tuple[str, str]] = []

	mdLinksList: list[str] = re.findall(r"\[.*?\]\(.*?\)", text)
	for mdLink in mdLinksList:
		anchorText = re.findall(r"\[.*?\]", mdLink)
		urlText = re.findall(r"\(.*?\)", mdLink)

		data: tuple[str, str] = (anchorText[0][1:-1], urlText[0][1:-1])
		linkData.append(data)

	return linkData

#testLinkText = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
#print(extractMDLinks(testLinkText))
