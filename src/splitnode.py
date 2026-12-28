from textnode import TextNode, TextType
import re

def splitNodesDelimiter(oldNodes:list[TextNode], delimiter:str, newType:TextType) -> list[TextNode]:
	allNodes: list[TextNode] = []

	for node in oldNodes:
		if (node.textType is not TextType.TEXT):
			allNodes.append(node)
		else:
			nodeWords: list[str] = node.text.split(delimiter)
			if (len(nodeWords) == 2):
				raise Exception("Error: No closing delimiter for this special text type")
			else:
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

def splitNodesImage(oldNodes: list[TextNode]) -> list[TextNode]:
	allNodes: list[TextNode] = []

	for node in oldNodes:
		if (node.textType is not TextType.TEXT):
			allNodes.append(node)
		else:
			imageData: list[tuple[str, str]] = extractMDImages(node.text)

			if (len(imageData) == 0):
				allNodes.append(node)
			else:
				remainingText = node.text
				for i in range(len(imageData)):
					splitParts = remainingText.partition(f"![{imageData[i][0]}]({imageData[i][1]})")
					if (splitParts[0] != ""):
						allNodes.append(TextNode(splitParts[0], TextType.TEXT))
					#Words, Type, Url
					allNodes.append(TextNode(imageData[i][0], TextType.IMAGE, imageData[i][1]))
					remainingText = splitParts[2]

				if (remainingText != ""):
					allNodes.append(TextNode(remainingText, TextType.TEXT))

	return allNodes

#nodeText = "This text has ![one image](https://fake.image.net), but it also has ![another image](https://fake.image.again) somewhere in it"
#testNode = TextNode(nodeText, TextType.TEXT)
#newNodes = splitNodesImage([testNode])
#for node in newNodes:
	#print(node)

def splitNodesLink(oldNodes: list[TextNode]) -> list[TextNode]:
	allNodes: list[TextNode] = []

	for node in oldNodes:
		if (node.textType is not TextType.TEXT):
			allNodes.append(node)
		else:
			linkData: list[tuple[str, str]] = extractMDLinks(node.text)

			if (len(linkData) == 0):
				allNodes.append(node)
			else:
				remainingText = node.text
				for i in range(len(linkData)):
					splitParts = remainingText.partition(f"[{linkData[i][0]}]({linkData[i][1]})")
					if (splitParts[0] != ""):
						allNodes.append(TextNode(splitParts[0], TextType.TEXT))
					#Anchor text, Type, Url
					allNodes.append(TextNode(linkData[i][0], TextType.LINK, linkData[i][1]))
					remainingText = splitParts[2]

				if (remainingText != ""):
					allNodes.append(TextNode(remainingText, TextType.TEXT))

	return allNodes

#testNode = TextNode("This text contains a link [to boot.dev](https://www.boot.dev) and another link [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT)
#newNodes = splitNodesLink([testNode])
#for node in newNodes:
	#print(node)

def textToNodes(text: str) -> list[TextNode]:
	originNode = TextNode(text, TextType.TEXT)
	allNodes: list[TextNode] = [originNode,]

	allNodes = splitNodesDelimiter(allNodes, "**", TextType.BOLD)
	allNodes = splitNodesDelimiter(allNodes, "_", TextType.ITALIC)
	allNodes = splitNodesDelimiter(allNodes, "`", TextType.CODE)
	allNodes = splitNodesImage(allNodes)
	allNodes = splitNodesLink(allNodes)

	return allNodes

#words = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
#newNodes = textToNodes(words)
#for node in newNodes:
	#print(node)
