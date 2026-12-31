def main():
    
    from textnode import TextNode,TextType
    from htmlnode import HTMLNode

    node1 = TextNode("This is a some anchor tab",text_type=TextType.LINK_TEXT.value,url = "https://www.boot.dev")

    print(node1)
    tag = "a"
    value = "Clickme!"
    props_dict = {
    "href": "https://www.google.com",
    "target": "_blank",}
    
    node2 = HTMLNode(tag,value,props=props_dict)
    print(node2.props_to_html())
    print(node2)

    


if __name__ == "__main__":
    main()
