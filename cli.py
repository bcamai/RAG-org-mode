import argparse
import index


#def index(path):
#    print(f"indexing {path}")

def search(query):
    print(f"searching {query}")

def ask(question):
    print(f"asking {question}")


parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers(dest="command")

index_parser = subparsers.add_parser("index")
index_parser.add_argument("path")

search_parser = subparsers.add_parser("search")
search_parser.add_argument("query")

search_parser = subparsers.add_parser("ask")
search_parser.add_argument("question")

args = parser.parse_args()

if args.command == "index":
    index.indexer(args.path)

elif args.command == "search":
    search(args.query)

elif args.command == "ask":
    ask(args.question)
