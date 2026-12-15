import os

TEXT = """THE FORMULA (Google Sheets, paste in B2)
=SORT(UNIQUE(FILTER(A2:A,A2:A<>"")))

It reads messy column A, drops blanks, removes duplicates and spills
the survivors down column B in order. One paste replaces an hour of
deleting repeats by hand from a mailing or sign-up list.

EXAMPLE
A (input)     B (result)
pear          apple
apple         kiwi
pear          pear
(blank)
kiwi
apple

WHEN TO REACH FOR IT
Any long pasted list where you need each value once, in order, and the
source column keeps growing: new rows in A join the result on their own.

ERROR CHECKLIST
#REF! in B: something already sits below B2; clear column B first.
Numbers sort before text: a value stored as text ("42") is not 42;
retype the column with Format > Number if the order looks wrong.
Near-duplicates survive: "Pear" and "pear " differ; clean case and
trailing spaces in the source if they must count as one.
Empty result: check the list really starts at A2, not below a header
row the FILTER range does not cover.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
