from enum import Enum
import re

class BlockType(Enum):
	PARAGRAPH = "paragraph"
	HEADING = "1-6# heading"
	CODE = "```code```"
	QUOTE = ">quote"
	UNORDERED_LIST = "- unordered list"
	ORDERED_LIST = "#. ordered list"

def markdownToBlocks(markdown: str) -> list[str]:
	blocks: list[str] = []

	mdSplit = markdown.split("\n\n")
	for block in mdSplit:
		if (block.strip() != ""):
			blocks.append(block.strip())

	return blocks

def blockToBlockType(mdBlock: str) -> BlockType:
	lines = mdBlock.split("\n")

	if (re.match(r"^#{1,6} ", mdBlock)):
		return BlockType.HEADING
	elif ((lines[0] == "```") and (lines[-1] == "```")):
		return BlockType.CODE
	else:
		quoteLines = 0
		unListLines = 0
		orListLines = 0

		for i in range(len(lines)):
			orListRegex = r"^" + f"{i+1}" + r"\. "

			if (re.match(r"^>", lines[i])):
				quoteLines += 1
			if (re.match(r"^- ", lines[i])):
				unListLines += 1
			if (re.match(orListRegex, lines[i])):
				orListLines += 1

		if (quoteLines == len(lines)):
			return BlockType.QUOTE
		elif (unListLines == len(lines)):
			return BlockType.UNORDERED_LIST
		elif (orListLines == len(lines)):
			return BlockType.ORDERED_LIST
		else:
			return BlockType.PARAGRAPH
