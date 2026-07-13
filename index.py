from parser import OrgModeParser, MarkdownParser, printNode
import chunker
import db
import os

def indexer(path):
    org_parser = OrgModeParser()
    md_parser = MarkdownParser()
    for e in os.scandir(path):
        if e.is_file():
            if e.name.endswith(".org"):
                with open(e.path, "r") as f:
                    print("Content of", e.name, ":")
                    nodes = org_parser.parse(f)
                    for i, node in enumerate(nodes):
                        print("Node ", i, "Heading: ", node.heading, "Content: ", node.content)
                        printNode(node)
                    f.close
            elif e.name.endswith(".md"):
                with open(e.path, "r") as f:
                    print("Content of", e.name, ":")
                    nodes = md_parser.parse(f)
                    for i, node in enumerate(nodes):
                        print("Node ", i, "Heading: ", node.heading, "Content: ", node.content)
                        printNode(node)

