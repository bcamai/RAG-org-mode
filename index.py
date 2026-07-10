import os


class Node:
    def __init__(self, heading, depth, content="", children=None):
        self.heading = heading
        self.depth = depth
        self.content = content
        self.children = [] if children is None else children


class OrgModeParser:
    def parse(self, f):
        line = next(f)
        depth, index = self.parseTitle(line)
        base_node = Node(line[index:].strip(), depth)
        stack = []
        stack.append(base_node)
        while f and stack:
            line = next(f, None)
            if line == None:
                break
            if len(line) > 1:
                depth, index = self.parseLine(line)
                if not depth:
                    stack[-1].content += line.strip() + " "
                else:
                    new_node = Node(line[index:], depth)
                    while stack and depth <= stack[-1].depth:
                        node = stack.pop()
                        if stack and stack[-1] != node:
                            stack[-1].children.append(node)
                    stack.append(new_node)

        while stack:
            node = stack.pop()
            if stack:
                stack[-1].children.append(node)
        return [base_node]

    def parseTitle(self,line):
        index = 0
        while index < len(line) and line[index] != " ":
            index += 1
        return (0, index + 1)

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

def printNode(node):
    for child in node.children:
        print("Header: ", child.heading, "Content: ", child.content, "Depth: ", child.depth)
        printNode(child)

def indexer(path):
    parser = OrgModeParser()
    for e in os.scandir(path):
        if e.is_file():
            with open(e.path, "r") as f:
                print("Content of", e.name, ":")
                nodes = parser.parse(f)
                for i, node in enumerate(nodes):
                    print("Node ", i, "Heading: ", node.heading, "Content: ", node.content)
                    printNode(node)

