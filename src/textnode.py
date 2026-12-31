from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    """Enumerates the supported inline text formatting types."""

    # The supported kinds of inline text that can be converted to HTML.
    PLAIN_TEXT = "text"
    BOLD_TEXT = "bold"
    ITALIC_TEXT = "italic"
    CODE_TEXT = "code"
    LINK_TEXT = "link"
    IMAGE_TEXT = "image"


class TextNode:
    """Represents a piece of text, its formatting type, and an optional URL."""

    def __init__(self, text ,text_type ,url = None) -> None:
        # Store the text, its formatting type, and an optional link or image URL.
        self.text = text
        self.text_type = text_type
        self.url = url 

    def __eq__(self, other: object) -> bool:
        # TextNodes are equal when all of their stored values match.
        if not isinstance(other, TextNode):
            return False
        return ( self.text, self.text_type, self.url) == ( other.text, other.text_type, other.url)

    def __repr__(self) -> str:
        # Provide a readable representation for debugging and test failures.
        return f"TextNode({self.text},{self.text_type},{self.url})"

def text_node_to_html_node(textnode: TextNode) -> LeafNode:
    # Map each text type to the corresponding HTML element.
    if textnode.text_type == TextType.PLAIN_TEXT:
        return LeafNode(None,textnode.text_type)

    if textnode.text_type == TextType.BOLD_TEXT:
        return LeafNode("b",textnode.text_type)

    if textnode.text_type == TextType.ITALIC_TEXT:
        return LeafNode("i",textnode.text_type) 

    if textnode.text_type == TextType.CODE_TEXT:
        return LeafNode("code",textnode.text_type) 
    
    if textnode.text_type == TextType.LINK_TEXT:
        return LeafNode("a",textnode.text_type) 

    if textnode.text_type == TextType.IMAGE_TEXT:
        # Images use the node text as alternative text and the URL as the source.
        return LeafNode("img","",{"src":textnode.url , "alt":textnode.text})

    # Reject unsupported text types instead of silently creating invalid HTML.
    raise ValueError(f"Not valid texttype : {textnode.text_type}")

        
         
        


        

    