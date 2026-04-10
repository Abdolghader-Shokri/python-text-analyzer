```markdown
# Text Analyzer

A simple command‑line tool written in Python that analyzes a piece of text and provides useful statistics such as word count, sentence count, and the most frequent word.

This project was created to practice fundamental Python programming concepts including string processing, data structures, and basic text analysis.

## Overview

The program asks the user to enter a block of text. After receiving the input, it analyzes the text and calculates several statistics that describe its structure and content. The goal of this project is to demonstrate how Python can process and analyze textual data using built‑in data structures such as lists, dictionaries, and sets.

## Features

The analyzer extracts the following information from the input text:

- Total number of characters
- Total number of words
- Total number of sentences
- Number of unique words
- Most frequently used word and its frequency

The program processes the text by converting it to lowercase and splitting it into words, ensuring that word analysis is consistent regardless of capitalization.

## Project Structure

```
text-analyzer
│
├── analyzer.py
├── README.md
└── .gitignore
```

## Requirements

- Python 3.x

You can verify your Python installation using:

```
python --version
```

or

```
python3 --version
```

## Running the Program

Navigate to the project directory and run the script:

```
python analyzer.py
```

or

```
python3 analyzer.py
```

The program will prompt you to enter a text.

Example:

```
Enter a text: Python is great. Python is simple and powerful!
```

Output example:

```
Text Analysis Results
----------------------

Characters: 47
Words: 8
Sentences: 2
Unique words: 6
Most common word: 'python' (2 times)
```

## Concepts Practiced

This project focuses on strengthening several core Python concepts, including working with strings and text processing, creating reusable functions, using loops and conditional statements, handling collections such as lists, dictionaries, and sets, and implementing simple data analysis logic.

## Possible Improvements

Future improvements could make the analyzer more powerful and realistic. For example, punctuation could be cleaned from words before analysis, the program could support reading text from files, additional statistics such as average word length could be calculated, and the tool could be extended into a small natural language processing utility.

## License

This project is intended for learning and educational purposes.
```