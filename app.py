from methods.extract import Extractor
from methods.transform import Transformer
from methods.load import Loader
import sys

def run(url):
    file_name = "_".join(url.split("/")[2::]).replace(".", "_")

    tables = Extractor().get_tags(url, "table")

    for idx, table in enumerate(tables):
        df = Transformer().transform(table)
        Loader().save(f"{file_name}_table_{idx}.csv", df)
    
def main():
    for idx, url in enumerate(sys.argv[1:], start=1):
        print(f"Processing URL: {url} ({idx}/{len(sys.argv) - 1})")
        run(url)

if __name__ == "__main__":
    main()