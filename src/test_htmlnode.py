import unittest
from htmlnode import HTMLNode,LeafNode,ParentNode
from textnode import TextNode , TextType ,text_node_to_html_node

class TestHTMLNode(unittest.TestCase):

    def test_props_to_html(self):
        # HTML properties should be rendered as space-separated attributes.
        tag = "a"
        value = "Clickme!"
        props_dict = {
            "href": "https://www.google.com",
            "target": "_blank",}

        req_props = 'href="https://www.google.com" target="_blank"'

        node1 = HTMLNode(tag,value,props=props_dict)
        node1_props = node1.props_to_html
        self.assertEqual(req_props,node1_props())

    def test_leaf_to_html_p(self):
        # A leaf node with a tag should render its opening and closing tags.
        node = LeafNode("p","Hello, World!").to_html()
        self.assertEqual(node,"<p>Hello, World!</p>")

    def test_leaf_to_html_a(self):
        # Leaf nodes should include their properties in the opening tag.
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"}).to_html()
        self.assertEqual(node,'<a href="https://www.google.com">Click me!</a>')

    def test_to_html_with_children(self):
        # A parent node should wrap the rendered HTML of its child.
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        # Rendering should work recursively through multiple levels.
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
        parent_node.to_html(),
        "<div><span><b>grandchild</b></span></div>",)


    def test_to_html_no_tag(self):
        # A parent node must have a tag before it can be rendered.
        parent_node = ParentNode(None, [LeafNode("span", "child")])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_no_children(self):
        # A parent node must receive a children list.
        parent_node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_empty_children_list(self):
        # An empty, valid children list should produce an empty element.
        parent_node = ParentNode("div", [])
        self.assertEqual(parent_node.to_html(), "<div></div>")

    def test_to_html_multiple_children(self):
        # Multiple children should be rendered in their original order.
        child1 = LeafNode("span", "first")
        child2 = LeafNode("b", "second")
        child3 = LeafNode(None, "plain text")
        parent_node = ParentNode("div", [child1, child2, child3])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>first</span><b>second</b>plain text</div>",
        )

    def test_to_html_with_props(self):
        # Parent properties belong on the parent's opening tag.
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], {"class": "container"})
        self.assertEqual(
            parent_node.to_html(),
            '<div class="container"><span>child</span></div>',
        )

    def test_to_html_deeply_nested(self):
        # Deep nesting should preserve the complete hierarchy in the output.
        great_grandchild = LeafNode("i", "deep")
        grandchild = ParentNode("b", [great_grandchild])
        child = ParentNode("span", [grandchild])
        parent_node = ParentNode("div", [child])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b><i>deep</i></b></span></div>",
        )

    def test_to_html_mixed_leaf_and_parent_children(self):
        # A parent can contain both leaf nodes and other parent nodes.
        leaf1 = LeafNode("p", "paragraph")
        nested_parent = ParentNode("ul", [LeafNode("li", "item1"), LeafNode("li", "item2")])
        parent_node = ParentNode("div", [leaf1, nested_parent])
        self.assertEqual(
            parent_node.to_html(),
            "<div><p>paragraph</p><ul><li>item1</li><li>item2</li></ul></div>",
        )

    def test_to_html_leaf_no_value_raises(self):
        # A leaf node cannot be rendered without text or another value.
        leaf = LeafNode("span", None)
        with self.assertRaises(ValueError):
            leaf.to_html()

    def test_to_html_leaf_no_tag_returns_raw_value(self):
        # A tagless leaf represents plain text and should not add HTML tags.
        leaf = LeafNode(None, "just text")
        self.assertEqual(leaf.to_html(), "just text")

    def text_node_to_html_node(self):
        # Plain text converts to a tagless HTML leaf node.
        node = TextNode("This is a text node", TextType.PLAIN_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")


    def test_image_text(self):
        # Image text becomes an img node with source and alternative text.
        node = TextNode("A description", TextType.IMAGE_TEXT, "https://example.com/img.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(
            html_node.props, {"src": "https://example.com/img.png", "alt": "A description"}
        )
        self.assertEqual(
            html_node.to_html(),
            '<img src="https://example.com/img.png" alt="A description"></img>',
        )


    def test_invalid_text_type_raises(self):
        # Unsupported text types should fail instead of producing invalid HTML.
        node = TextNode("text", TextType.PLAIN_TEXT)
        node.text_type  = "not_a_real_type"  # type: ignore # force an invalid state
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)

