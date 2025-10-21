import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType

class TestHTMLNode(unittest.TestCase):
    def test_repr(self):
        node = HTMLNode("<p>", "this is a paragraph", None, None)
        expected = "HTMLNode(<p>, this is a paragraph, None, None)"
        actual = f"{node}"
        self.assertEqual(expected, actual)

    def test_no_children(self):
        node = HTMLNode("<p>", "this is a paragraph", None, None)
        self.assertEqual(None, node.children)

    def test_no_props(self):
        node = HTMLNode("<p>", "this is a paragraph", None, None)
        self.assertEqual(None, node.props)

    def test_props_to_html(self):
        node = HTMLNode("<a>", "this is a link", None, {"href":"google.com"})
        expected = "href=\"google.com\" "
        actual = node.props_to_html()
        self.assertEqual(expected, actual)



class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(Exception) as e:
            node.to_html()
        self.assertEqual(str(e.exception), "must have a value")

    def test_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual("Hello, world!", node.to_html())

class TestParentNode(unittest.TestCase):
    def test_to_html_none_value(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", None),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        with self.assertRaises(Exception) as e:
            node.to_html()
        self.assertEqual(str(e.exception), "must have a value")

    def test_to_html_no_value_nested(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "bold text"),
                LeafNode(None, None),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        with self.assertRaises(Exception) as e:
            node.to_html()
        self.assertEqual(str(e.exception), "must have a value")

    def test_to_html(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )

        expected = "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>"
        actual = node.to_html()
        self.assertEqual(expected, actual)

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

