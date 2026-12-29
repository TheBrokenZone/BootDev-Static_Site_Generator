import unittest as ut
from blocknode import markdownToBlocks, blockToBlockType, BlockType

class TestBlockNode(ut.TestCase):
	def test_makeBlock(self):
		mdText = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
		newBlocks = markdownToBlocks(mdText)
		expected = [
			"This is **bolded** paragraph",
			"This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
			"- This is a list\n- with items",
		]
		self.assertEqual(newBlocks, expected)

	def test_oneBlock(self):
		mdText = """
```
This is a 
multi-line 
code block
```
"""
		newBlocks = markdownToBlocks(mdText)
		expected = [
			"```\nThis is a \nmulti-line \ncode block\n```",
		]
		self.assertEqual(newBlocks, expected)

	def test_blockTypeCode(self):
		mdText = """
```
This is a code block
Please do not be alarmed
```
"""
		mdBlocks = markdownToBlocks(mdText)
		mdType = blockToBlockType(mdBlocks[0])
		self.assertEqual(mdType, BlockType.CODE)

	def test_blockTypeHead(self):
		mdText = """
### This is a heading
It is specifically a Tier-3 heading
"""
		mdBlocks = markdownToBlocks(mdText)
		mdType = blockToBlockType(mdBlocks[0])
		self.assertEqual(mdType, BlockType.HEADING)

	def test_blockTypeQuote(self):
		mdText = """
>This is a block
>of quote text
> This one specifically has a space.
"""
		mdBlocks = markdownToBlocks(mdText)
		mdType = blockToBlockType(mdBlocks[0])
		self.assertEqual(mdType, BlockType.QUOTE)

	def test_blockTypeUnLst(self):
		mdText = """
- This is a list
- It is unordered
- It has elements
"""
		mdBlocks = markdownToBlocks(mdText)
		mdType = blockToBlockType(mdBlocks[0])
		self.assertEqual(mdType, BlockType.UNORDERED_LIST)

	def test_blockTypeOrList(self):
		mdText = """
1. This is a list
2. It is ordered
3. It has elements
"""
		mdBlocks = markdownToBlocks(mdText)
		mdType = blockToBlockType(mdBlocks[0])
		self.assertEqual(mdType, BlockType.ORDERED_LIST)

	def test_blockTypePara(self):
		mdText = """
```
1. This should be a paragraph
- But, it has elements of other types
> In an attempt to trip up the program
## It should resolve as a paragraph
"""
		mdBlocks = markdownToBlocks(mdText)
		mdType = blockToBlockType(mdBlocks[0])
		self.assertEqual(mdType, BlockType.PARAGRAPH)


if __name__ == "__main__":
	ut.main()
