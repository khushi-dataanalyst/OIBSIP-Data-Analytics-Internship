
# Autocomplete and Autocorrect System

## Project Overview
This project implements an Autocomplete and Autocorrect System using Python. It helps users find word suggestions while typing and correct incorrectly spelled words.

## Objectives
- Build an autocomplete system using word prefixes.
- Develop an autocorrect feature for misspelled words.
- Generate relevant word suggestions.
- Understand basic Natural Language Processing concepts.

## Dataset
- Dataset: English Words Dictionary
- Source: dwyl English Words
- Total words loaded: 370,105
- File: words_alpha.txt

## Technologies Used
- Python 3.12
- CSV
- Difflib
- Visual Studio Code

## Features

### 1. Autocomplete
Suggests words based on the prefix entered by the user.

Example:
- Input: app
- Output: apple, application, applicable, etc.

### 2. Autocorrect
Suggests possible correct spellings for incorrectly entered words using Python's difflib module.

Example:
- Input: pythn
- Suggested correction: python

### 3. Interactive Menu
Users can select autocomplete, autocorrect, or exit through a terminal menu.

## Project Workflow
1. Load the English word dictionary.
2. Remove duplicate words.
3. Accept a prefix or misspelled word.
4. Generate matching suggestions.
5. Display suggestions to the user.
6. Save sample results as CSV files.

## Output Files
- autocomplete_results.csv
- autocorrect_results.csv

## Project Structure

```text
Task_9_Autocomplete_Autocorrect/
│
├── data/
│   └── words_alpha.txt
│
├── output/
│   ├── autocomplete_results.csv
│   └── autocorrect_results.csv
│
├── screenshots/
├── analysis.py
└── README.md
```

## Conclusion
The project demonstrates how autocomplete and autocorrect systems can be developed using Python. It uses prefix matching for autocomplete and similarity matching for autocorrect. This project provides practical experience with text processing and basic NLP concepts.
