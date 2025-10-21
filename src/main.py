from textnode import TextNode, TextType
from htmlnode import LeafNode

print("hello world")

def main():
    text_node = TextNode('test text', TextType.PLAIN)
    print(text_node)



main()
