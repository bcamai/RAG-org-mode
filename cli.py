import argparse
import index


#def index(path):
#    print(f"indexing {path}")

def search(query):
    print(f"searching {query}")

def ask(question):
    print(f"asking {question}")

def main():
    parser = argparse.ArgumentParser()

    subparsers = parser.add_subparsers(dest="command")

    # Index
    index_parser = subparsers.add_parser("index", help="Indexing org/md directory")
    index_parser.add_argument("path", type=str, help="Directory path")


    # Search
    search_parser = subparsers.add_parser("search", help="Look up fraze in vector db")
    search_parser.add_argument("query", type=str, help="Search query")
    search_parser.add_argument("--limit", type=int, default=5, help="Max number of reasults")

    # Ask # TODO add local and cloud llms 
    search_parser = subparsers.add_parser("ask")
    search_parser.add_argument("question", type=str, help="Question")

    args = parser.parse_args()

    if args.command == "index":
        index.indexer(args.path)

    elif args.command == "search":
        search(args.query)

    elif args.command == "ask":
        ask(args.question)

if __name__ == "__main__":
    main()
