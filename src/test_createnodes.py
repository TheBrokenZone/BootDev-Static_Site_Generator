import unittest as ut
from createnodes import markdownToHtmlNode

class TestCreateNodes(ut.TestCase):
	def test_paragraphs(self):
		mdText = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
		newNode = markdownToHtmlNode(mdText)
		htmlText = newNode.toHtml()
		expected = "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>"
		self.assertEqual(htmlText, expected)

	def test_codeblock(self):
		mdText = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
		node = markdownToHtmlNode(mdText)
		htmlText = node.toHtml()
		expected = "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff</code></pre></div>"
		self.assertEqual(htmlText, expected)

	def test_heading(self):
		mdText = """
### This should be a heading with the tag **h3**
"""
		node = markdownToHtmlNode(mdText)
		htmlText = node.toHtml()
		expected = "<div><h3>This should be a heading with the tag <b>h3</b></h3></div>"
		self.assertEqual(htmlText, expected)

	def test_unorderedList(self):
		mdText = """
- This is a list
- It is unordered
- It has values
"""
		node = markdownToHtmlNode(mdText)
		htmlText = node.toHtml()
		expected = "<div><ul><li>This is a list</li><li>It is unordered</li><li>It has values</li></ul></div>"
		self.assertEqual(htmlText, expected)

	def test_orderedList(self):
		mdText = """
1. This is a list
2. It is ordered
3. It has values
"""
		node = markdownToHtmlNode(mdText)
		htmlText = node.toHtml()
		expected = "<div><ol><li>This is a list</li><li>It is ordered</li><li>It has values</li></ol></div>"
		self.assertEqual(htmlText, expected)

	def test_blockquote(self):
		mdText = """
>Oh, do not fret. Life isn't 
> all about sorcery. 
> You will find your 
> own way.

>Don't frown with regret; 
> peer forward with your head high.
"""
		node = markdownToHtmlNode(mdText)
		htmlText = node.toHtml()
		expected = "<div><blockquote>Oh, do not fret. Life isn't \nall about sorcery. \nYou will find your \nown way.</blockquote><blockquote>Don't frown with regret; \npeer forward with your head high.</blockquote></div>"
		self.assertEqual(htmlText, expected)


if __name__ == "__main__":
	ut.main()
