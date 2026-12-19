"""Two deliberately small, fictional worker submissions."""
import csv
from io import StringIO


def first(text):
    # Bug: assumes the last item is always an empty line.
    return revised("\n".join(text.split("\n")[:-1]))


def revised(text):
    return [row["id"] for row in csv.DictReader(StringIO(text, newline=""))]
