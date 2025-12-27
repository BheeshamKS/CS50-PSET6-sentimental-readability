# CS50 Problem Set 6 - Sentimental Readability

This repository contains my solution for the "Readability" problem from Harvard's CS50 course, reimplemented in Python. The program computes the approximate grade level needed to comprehend some text using the Coleman-Liau index.

## Files

`readability.py` : The main script that analyzes the input text and outputs the reading grade level.

## Description

The program determines the reading level of a text by analyzing the relationship between the number of letters, words, and sentences. It uses Python's string manipulation capabilities to count these elements efficiently.

The program follows these steps:

- Input: It prompts the user to type in a string of text.
- Analysis: It iterates through the text to count:

  - Letters: Any uppercase or lowercase alphabetical character.
  - Words: Sequences of characters separated by spaces.
  - Sentences: Sequences ending with a period (`.`), exclamation point (`!`), or question mark (`?`).

- Calculation: It applies the Coleman-Liau index formula: `index = 0.0588 * L - 0.296 * S - 15.8` Where `L` is the average number of letters per 100 words, and `S` is the average number of sentences per 100 words.

- Output: It rounds the resulting index to the nearest integer and prints the grade level.

## Output Behavior

The program handles specific edge cases for the resulting index:

Grade 16+: If the index is 16 or higher.

Before Grade 1: If the index is less than 1.

Grade X: For any index between 1 and 15 (inclusive).

## Example Run

```bash
$ python readability.py
Text: Congratulations! Today is your day. You're off to Great Places! You're off and away!
Grade 3
```

## How to Run

Ensure you have Python installed, then run the script directly:

```bash
python readability.py
```
