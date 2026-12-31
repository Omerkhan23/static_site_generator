


from typing import Any


class HTMLNode:
    
    def __init__(self,tag=None , value =None , children=None , props = None):
        self.tag = tag
        self.value = value
        self.children = children
        # Props stores the node's HTML attributes as a dictionary.
        self.props = props

    def to_html(self):
        # Each subclass defines how it converts itself to HTML.
        raise NotImplementedError

    def props_to_html(self) ->str:

        if self.props is None:
            return ""

        else:
            attributes = ''
            for key, value in self.props.items():
                attributes += f' {key}="{value}"'

            # Remove the leading space before returning the attributes.
            return attributes.strip()

    def __repr__(self) ->str:

        # Return a readable representation for debugging.
        return f"HTMLNode[tag = {self.tag}\n value = {self.value}\n children = {self.children}\n props = {self.props}]"
    



class LeafNode(HTMLNode):

    def __init__(self, tag , value, props=None):
        # A leaf node contains text and has no child nodes.
        super().__init__(tag, value, None , props)

    def to_html(self):
        # A leaf node must have a value to render.
        if self.value == None:
            raise ValueError("Leafnode must have a value")

        # Without a tag, render the value as plain text.
        if self.tag == None:
            return f"{self.value}"

        else:
            # Wrap the value in its tag and include any attributes.
            if self.props == None:
                return f"<{self.tag}>{self.value}</{self.tag}>"
            else:
                return f"<{self.tag} {self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:

        return f"HTMLNode[tag = {self.tag}\n value = {self.value}\n props = {self.props}]"



class ParentNode(HTMLNode):

    def __init__(self, tag, children, props=None):

        super().__init__(tag, None, children, props)

    def to_html(self):

        if self.tag == None:
            raise ValueError("ParentNode requires a tag")
        if self.children == None:
            raise ValueError("ParentNode requires children tag")
        else:
            if self.props == None:
                # Render the child nodes inside the parent tag.
                return f"<{self.tag}>{''.join(child.to_html() for child in self.children)}</{self.tag}>"

            else:
                return f"<{self.tag} {self.props_to_html()}>{''.join(child.to_html() for child in self.children)}</{self.tag}>"
                # Render the child nodes inside the parent tag with its attributes.



        




    





