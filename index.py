import os

class Node:
    def __init__(self, heading, depth, content, children=[]):
        self.heading = heading
        self.depth = depth
        self.content = content
        self.children = children


class OrgModeParser:
    def parse(self, f):
        nodes = []
        heading = ""
        content = ""
        depth = 0
        for line in f:
            if len(line) > 1:
                depth, index = self.parseLine(line)
                if depth:
                    if heading:
                        nodes.append(Node(heading, depth, content))
                    heading = line[index:].strip()
                    content = ""
                else:
                    content += line
        if heading:
            nodes.append(Node(heading, depth, content))
        return nodes

    def parseLine(self, line):
        """Returns tuple (depth (is heading), index)"""
        depth = 0
        index = 0
        if line[index] == "*":
            depth += 1
            index += 1
            while index < len(line) and line[index] == "*":
                depth += 1
                index += 1
            if line[index] != " ":
                depth = 0
                return (depth, index)
            else:
                while line[index] == " ":
                    index += 1
        return (depth, index)


class MarkdownParser:
    def parse(self, f):
        pass

def indexer(path):
    parser = OrgModeParser()
    for e in os.scandir(path):
        if e.is_file():
            with open(e.path, "r") as f:
                print("Content of", e.name, ":")
                nodes = parser.parse(f)
                for i, node in enumerate(nodes):
                    print("Node ", i, "Heading: ", node.heading, "Content: ", node.content)
