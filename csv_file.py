import pandas as pd

path = "data/datairis.csv"

df = pd.read_csv(path)

print(df)

print(dir(pd))

from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import read_excel


def split_text(text):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=100,
        chunk_overlap=20,
        length_function=len,
    )

    chunks = text_splitter.split_text(text)
    return chunks


if __name__ == "__main__":
    text = read_excel("data/student_marks_100.xlsx")
    chunks = split_text(text)

    print("Total chunks:", len(chunks))
    print(chunks[0])