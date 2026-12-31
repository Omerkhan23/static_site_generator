import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)

    def test_noteq(self):
        node1 = TextNode("this is a node1",TextType.BOLD_TEXT)
        node2 = TextNode("this is a node2",TextType.ITALIC_TEXT)
        self.assertNotEqual(node1,node2)

    def test_noteq_url(self):
        node1 = TextNode("this is a node1",TextType.IMAGE_TEXT,url=None)
        node2 = TextNode("this is a node2",TextType.IMAGE_TEXT, "https://boot.dev/image.png")
        node3 = TextNode("this is a node3",TextType.IMAGE_TEXT,"https://Odinproject/image.png")

        self.assertNotEqual(node1,node2)
        self.assertNotEqual(node2,node3)
          


if __name__ == "__main__":
    unittest.main()



