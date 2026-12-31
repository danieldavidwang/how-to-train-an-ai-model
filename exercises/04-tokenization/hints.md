# Part 4 · Hints

Open one hint, then go back to [your code](../../model/tokenizer.py) and try a small example. The last hint in each section gets more specific.

## decode

<details>
<summary>Hint 1</summary>

What does one ID point to? Try writing down the bytes for two neighbouring IDs.

</details>

<details>
<summary>Hint 2</summary>

Suppose the first ID gives you bytes 228 and 189. The second gives you 160. Which of those pieces could you decode as UTF-8 on its own?

</details>

<details>
<summary>Hint 3</summary>

A bytes object has a `.join()` method. Try using an empty byte string as the separator. Where would you put the single call to `.decode("utf-8")`?

</details>

## merge

<details>
<summary>Hint 1</summary>

If the current pair matches, which ID should you visit next? What if it doesn’t?

</details>

<details>
<summary>Hint 2</summary>

Try tracing five identical IDs on paper. Mark each one as you consume it.

</details>

<details>
<summary>Hint 3</summary>

Build a new list. Use a position you can advance by one or two. Check that there is a next ID before looking at it.

</details>

## encode

<details>
<summary>Hint 1</summary>

What should happen if I give you no rules at all?

</details>

<details>
<summary>Hint 2</summary>

Try `list("你".encode("utf-8"))`. Which of your functions already knows what to do with a list of integers and one rule?

</details>

<details>
<summary>Hint 3</summary>

Take one rule at a time. Make sure the next rule sees the output of the previous one.

</details>

## train

<details>
<summary>Hint 1</summary>

Start with one merge. Would joining all your examples into one long string create any pairs that weren’t there before?

</details>

<details>
<summary>Hint 2</summary>

Use a tuple of neighbouring IDs as a dictionary key. Count every occurrence. In Python 3.9 a dictionary remembers insertion order, and `max` keeps the first maximum it encounters.

</details>

<details>
<summary>Hint 3</summary>

The length of the vocabulary tells you the next ID. Which two byte strings should go there? Save the pair and its new ID, apply it separately to each row and start a fresh count. Check for an empty count before choosing a winner.

</details>

[Back to the exercise](README.md)
