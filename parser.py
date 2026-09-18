import os


class Node:
    def __init__(self, heading, depth, content="", children=None):
        self.heading = heading
        self.depth = depth
        self.content = content
        self.children = [] if children is None else children


class OrgModeParser:
    def parse(self, f):
        title = "Untitled"
        line = next(f, None)
        while line is not None and not line.startswith("*"): # TODO handle empty files and files without title but with content with depth 0
            if line.lower().startswith("#+title:"):
                title = line[8:].strip()
            line = next(f, None)
        base_node = Node(title, 0) 
        stack = [base_node]
        while line is not None:
            line = next(f, None)
            if line == None:
                break
            #if len(line) > 1: Formating is important information for chunking, don't delete empty lines
            depth, index = self.parseLine(line)
            if not depth:
                #stack[-1].content += line.strip() + " "
                stack[-1].content += line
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
        title = os.path.basename(f.name)
        content = ""
        line = next(f, None)
        while line is not None and not line.startswith("#"):
            content += line
            line = next(f, None)
        base_node = Node(title, 0, content) 
        stack = [base_node]
        while line is not None:
            line = next(f, None)
            if line == None:
                break
            #if len(line) > 1: Important information for chunking
            depth, index = self.parseLine(line)
            if not depth:
                #stack[-1].content += line.strip() + " "
                stack[-1].content += line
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


    def parseLine(self, line):
        """Returns tuple (depth (is heading), index)"""
        depth = 0
        index = 0
        if line[index] == "#":
            depth += 1
            index += 1
            while index < len(line) and line[index] == "#":
                depth += 1
                index += 1
            if line[index] != " ":
                depth = 0
                return (depth, index)
            else:
                while line[index] == " ":
                    index += 1
        return (depth, index)

def printNode(node):
    for child in node.children:
        print("Header: ", child.heading, "Content: ", child.content, "Depth: ", child.depth)
        printNode(child)

