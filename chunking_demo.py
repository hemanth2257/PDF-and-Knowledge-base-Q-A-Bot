"""40-word windows with 10-word overlap (step size = 30)."""
import re
text = """A student visits the library to borrow a textbook for an upcoming examination.
The library assistant checks the student identity card and records the book issue date.
Students should keep borrowed books safe and return them before the due date.
If a book is needed for a longer period, the student may request one renewal.
A reserved book cannot be renewed because another student is waiting to use it.
Reference books are available for reading inside the library and cannot be taken home.
The library sends reminders to help students avoid late return fees.
Students can ask the librarian for help locating books, journals, and study materials.
The reading room should remain quiet so everyone can concentrate on learning.
At closing time, students must return any reference material to the service desk."""
words = re.findall(r"\S+", text)
size, overlap = 40, 10
chunks = []
for start in range(0, len(words), size-overlap):
    part = words[start:start+size]
    if not part: break
    chunks.append((start, " ".join(part)))
    if start + size >= len(words): break
print("Word count:", len(words))
for i, (start, chunk) in enumerate(chunks, 1):
    print(f"Chunk {i}: start offset={start}, words={len(chunk.split())}")
    print(chunk, "\n")
# Boundary sentence to inspect: sentence split across the 40-word boundary, if any.
print("Boundary check: compare the last sentence fragment of one chunk with the first fragment of the next.")
