class HTMLNode():
	def __init__(self, tag:str|None = None, value:str|None = None, children:list["HTMLNode"]|None = None, props:dict|None = None):
		self.tag = tag
		self.value = value
		self.children = children
		self.props = props

	def toHtml(self):
		raise NotImplementedError()

	def propsToHtml(self) -> str:
		if (isinstance(self.props, dict)):
			allAttributes: str = ""
			for entry in self.props:
				allAttributes += f' {entry}="{self.props[entry]}"'
			return allAttributes
		else:
			return ""

	def __eq__(self, other:"HTMLNode") -> bool:
		if (self.tag != other.tag):
			return False
		if (self.value != other.value):
			return False
		if (self.children != other.children):
			return False
		if (self.props != other.props):
			return False

		return True

	def __repr__(self) -> str:
		return (f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.propsToHtml()})")


class LeafNode(HTMLNode):
	def __init__(self, tag:str|None, value:str, props:dict|None = None):
		super().__init__(tag, value, props=props)

	def toHtml(self) -> str:
		if (self.value == None):
			raise ValueError("Error: Leaf nodes MUST have a value")
		if (self.tag == None):
			return (f"{self.value}")
		else:
			return (f'<{self.tag}{self.propsToHtml()}>{self.value}</{self.tag}>')

	def __repr__(self) -> str:
		return (f"LeafNode({self.tag}, {self.value}, {self.propsToHtml()})")


class ParentNode(HTMLNode):
	def __init__(self, tag:str, children:list[HTMLNode], props:dict|None = None):
		super().__init__(tag=tag, children=children, props=props)

	def toHtml(self) -> str:
		if (self.tag == None):
			raise ValueError("Error: Parent nodes MUST have a tag")
		if (self.children == None):
			raise ValueError("Error: Parent nodes MUST have children")
		else:
			fullHtml: str = f"<{self.tag}{self.propsToHtml()}>"
			for child in self.children:
				fullHtml += child.toHtml()

			return fullHtml + f"</{self.tag}>"
