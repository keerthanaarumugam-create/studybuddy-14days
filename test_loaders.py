from studybuddy.loaders import (
    load_all,
    load_web_page
)

# Load PDF and TXT files
documents = load_all("data")

print("Total documents:", len(documents))

for doc in documents:
    print("\nMetadata:", doc.metadata)
    print("Content:", doc.page_content[:200])


# Load a web page
url = "https://en.wikipedia.org/wiki/Artificial_intelligence"

web_docs = load_web_page(url)

print("\nWeb documents:", len(web_docs))

for doc in web_docs:
    print("Web metadata:", doc.metadata)




