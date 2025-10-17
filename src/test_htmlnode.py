import unittest

from htmlnode import HTMLNode, LeafNode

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

