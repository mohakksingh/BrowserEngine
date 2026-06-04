class Node:
    def __init__(self, node_type, children=None):
        self.node_type = node_type
        self.children = children or []


class Text:
    def __init__(self, data):
        self.data = data

class Comment:
    def __init__(self,data):
        self.data=data

class ElementData:
    def __init__(self, tag_name, attrs=None):
        self.tag_name = tag_name
        self.attrs = attrs or {}


def text(data):
    return Node(Text(data))


def elem(tag_name, attrs=None, children=None):
    return Node(
        ElementData(tag_name, attrs),
        children
    )
    
def comment(data):
    return Node(Comment(data))

def pretty_print(node,indent=0):
    spaces = " " * indent
    
    if isinstance(node.node_type,Text):
        print(spaces+ node.node_type.data)
        return
    
    if isinstance(node.node_type,Comment):
        print(spaces + f"<!--{node.node_type.data}-->")
        return

    print(spaces+ f"<{node.node_type.tag_name}>")
    
    for child in node.children:
        pretty_print(child,indent+1)
        
    print(spaces+ f"</{node.node_type.tag_name}>")


node = elem(
    "html",
    {},
    [
        comment("This is a comment"),

        elem(
            "body",
            {},
            [
                elem(
                    "h1",
                    {},
                    [text("Hello World")]
                )
            ]
        )
    ]
)


pretty_print(node)
