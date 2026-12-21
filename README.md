<div align="center">

<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="Python Logo" width="80" height="80" />

# Python Daily Pattern Programming

**A curated daily collection of pattern printing challenges to master loops, logic, and problem-solving in Python.**

<p align="center">
  <img src="https://img.shields.io/badge/Language-Python%203.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Badge" />
  <img src="https://img.shields.io/badge/Skill-Problem%20Solving-FFA116?style=for-the-badge&logo=leetcode&logoColor=white" alt="Problem Solving Badge" />
  <img src="https://img.shields.io/badge/Challenge-Daily%20Uploads-2ea44f?style=for-the-badge&logo=github&logoColor=white" alt="Daily Badge" />
  <br>
  <img src="https://img.shields.io/badge/Status-Active-007ACC?style=for-the-badge" alt="Status Badge" />
</p>

[Browse Patterns](#-daily-patterns-tracker) • [Repository Structure](#-repository-structure) • [How to Run](#-how-to-run) • [Logic Cheat Sheet](#-logic-building-cheat-sheet)

</div>

---

## 📌 About The Project

Pattern printing is one of the best ways to build a rock-solid foundation in:
- Nested loop mechanics (outer loops for rows, inner loops for columns/spaces)
- Mathematical and index manipulation
- Spatial reasoning and algorithmic thinking

This repository tracks my journey of uploading **at least one new pattern problem every day**, complete with multiple approaches (nested loops vs. string multiplication) and visual output examples.

---

## 📂 Repository Structure

```plaintext
Patterns/
│
├── Star-Pattern/                    # Star & symbol patterns
│   ├── LeftSideTriangle.py          # Day 01: Left-sided upright triangle
│   ├── LeftReverseTriangle.py       # Day 02: Inverted left-sided triangle
│   ├── LeftTriangleOutline.py       # Day 03: Hollow left-sided triangle outline
│   ├── LeftTriangleInvertedOutline.py # Day 04: Hollow inverted left-sided triangle outline
│   ├── RightSideTriangle.py         # Day 05: Right-sided upright triangle
│   ├── RightInvertedTriangle.py     # Day 06: Inverted right-sided triangle
│   ├── RightTriangleOutline.py      # Day 07: Hollow right-sided triangle outline
│   ├── RightTriangleInvertedOutline.py # Day 08: Hollow inverted right-sided triangle outline
│   ├── CenterTriangle.py            # Day 09: Equilateral centered triangle
│   ├── CenterInvertedTriangle.py    # Day 10: Inverted centered triangle
│   ├── CenterTriangleOutline.py     # Day 11: Hollow centered triangle outline
│   ├── CenterInvertedTriangleOutline.py # Day 12: Hollow inverted centered triangle outline
│   ├── DiamondPattern.py            # Day 13: Solid diamond star pattern
│   ├── HollowDiamond.py             # Day 14: Hollow diamond outline
│   ├── HourglassPattern.py          # Day 15: Solid hourglass star pattern
│   ├── HollowHourglass.py           # Day 16: Hollow hourglass outline
│   ├── SolidSquare.py               # Day 17: Solid star square
│   ├── HollowSquare.py              # Day 18: Hollow square outline
│   ├── RhombusPattern.py            # Day 19: Solid slanted rhombus
│   └── HollowRhombus.py             # Day 20: Hollow slanted rhombus
│
├── Number-Pattern/                  # Number triangles, Pascal, Floyd's
│   ├── NumberTriangle.py            # Day 21: Increasing number left triangle
│   ├── RepeatedNumberTriangle.py    # Day 22: Repeated row number triangle
│   ├── InvertedNumberTriangle.py    # Day 23: Inverted number triangle
│   ├── ReverseNumberTriangle.py     # Day 24: Reverse countdown number triangle
│   ├── RightNumberTriangle.py       # Day 25: Right-aligned number triangle
│   ├── NumberPyramid.py             # Day 26: Centered number pyramid
│   ├── PalindromeNumberPyramid.py   # Day 27: Palindromic number pyramid
│   ├── FloydsTriangle.py            # Day 28: Floyd's sequential number triangle
│   ├── PascalsTriangle.py           # Day 29: Pascal's binomial triangle
│   └── NumberDiamond.py             # Day 30: Symmetric number diamond
│
├── Alphabet-Pattern/                # (Upcoming) Character pyramids, letter matrices
└── Advanced-Pattern/                # (Upcoming) Hollow shapes, butterfly, spirals
```

---

## 📅 Daily Patterns Tracker

| Day | Pattern Name | Category | Code Link | Visual Preview |
|:---:|:---|:---:|:---:|:---|
| **01** | Left-Sided Triangle | Star | [`LeftSideTriangle.py`](./Star-Pattern/LeftSideTriangle.py) | `*`<br>`**`<br>`***` |
| **02** | Left Reverse Triangle | Star | [`LeftReverseTriangle.py`](./Star-Pattern/LeftReverseTriangle.py) | `***`<br>`**`<br>`*` |
| **03** | Left Triangle Outline | Star | [`LeftTriangleOutline.py`](./Star-Pattern/LeftTriangleOutline.py) | `*`<br>`**`<br>`* *`<br>`*  *`<br>`*****` |
| **04** | Inverted Left Triangle Outline | Star | [`LeftTriangleInvertedOutline.py`](./Star-Pattern/LeftTriangleInvertedOutline.py) | `*****`<br>`*  *`<br>`* *`<br>`**`<br>`*` |
| **05** | Right-Sided Triangle | Star | [`RightSideTriangle.py`](./Star-Pattern/RightSideTriangle.py) | `  *`<br>` **`<br>`***` |
| **06** | Right Inverted Triangle | Star | [`RightInvertedTriangle.py`](./Star-Pattern/RightInvertedTriangle.py) | `***`<br>` **`<br>`  *` |
| **07** | Right Triangle Outline | Star | [`RightTriangleOutline.py`](./Star-Pattern/RightTriangleOutline.py) | `    *`<br>`   **`<br>`  * *`<br>` *  *`<br>`*****` |
| **08** | Inverted Right Triangle Outline | Star | [`RightTriangleInvertedOutline.py`](./Star-Pattern/RightTriangleInvertedOutline.py) | `*****`<br>` *  *`<br>`  * *`<br>`   **`<br>`    *` |
| **09** | Center Triangle | Star | [`CenterTriangle.py`](./Star-Pattern/CenterTriangle.py) | `  *`<br>` * *`<br>`* * *` |
| **10** | Center Inverted Triangle | Star | [`CenterInvertedTriangle.py`](./Star-Pattern/CenterInvertedTriangle.py) | `* * *`<br>` * *`<br>`  *` |
| **11** | Center Triangle Outline | Star | [`CenterTriangleOutline.py`](./Star-Pattern/CenterTriangleOutline.py) | `    *`<br>`   * *`<br>`  *   *`<br>` *     *`<br>`*********` |
| **12** | Center Inverted Triangle Outline | Star | [`CenterInvertedTriangleOutline.py`](./Star-Pattern/CenterInvertedTriangleOutline.py) | `*********`<br>` *     *`<br>`  *   *`<br>`   * *`<br>`    *` |
| **13** | Diamond Pattern | Star | [`DiamondPattern.py`](./Star-Pattern/DiamondPattern.py) | `  *`<br>` * *`<br>`* * *`<br>` * *`<br>`  *` |
| **14** | Hollow Diamond | Star | [`HollowDiamond.py`](./Star-Pattern/HollowDiamond.py) | `  *`<br>` * *`<br>`*   *`<br>` * *`<br>`  *` |
| **15** | Hourglass Pattern | Star | [`HourglassPattern.py`](./Star-Pattern/HourglassPattern.py) | `* * *`<br>` * *`<br>`  *`<br>` * *`<br>`* * *` |
| **16** | Hollow Hourglass | Star | [`HollowHourglass.py`](./Star-Pattern/HollowHourglass.py) | `*******`<br>` *   *`<br>`  * *`<br>`   *`<br>`  * *`<br>` *   *`<br>`*******` |
| **17** | Solid Square | Star | [`SolidSquare.py`](./Star-Pattern/SolidSquare.py) | `* * *`<br>`* * *`<br>`* * *` |
| **18** | Hollow Square | Star | [`HollowSquare.py`](./Star-Pattern/HollowSquare.py) | `* * * *`<br>`*     *`<br>`*     *`<br>`* * * *` |
| **19** | Rhombus Pattern | Star | [`RhombusPattern.py`](./Star-Pattern/RhombusPattern.py) | `  * * *`<br>` * * *`<br>`* * *` |
| **20** | Hollow Rhombus | Star | [`HollowRhombus.py`](./Star-Pattern/HollowRhombus.py) | `   * * * *`<br>`  *     *`<br>` *     *`<br>`* * * *` |
| **21** | Number Triangle | Number | [`NumberTriangle.py`](./Number-Pattern/NumberTriangle.py) | `1`<br>`1 2`<br>`1 2 3` |
| **22** | Repeated Number Triangle | Number | [`RepeatedNumberTriangle.py`](./Number-Pattern/RepeatedNumberTriangle.py) | `1`<br>`2 2`<br>`3 3 3` |
| **23** | Inverted Number Triangle | Number | [`InvertedNumberTriangle.py`](./Number-Pattern/InvertedNumberTriangle.py) | `1 2 3`<br>`1 2`<br>`1` |
| **24** | Reverse Number Triangle | Number | [`ReverseNumberTriangle.py`](./Number-Pattern/ReverseNumberTriangle.py) | `3 2 1`<br>`2 1`<br>`1` |
| **25** | Right Number Triangle | Number | [`RightNumberTriangle.py`](./Number-Pattern/RightNumberTriangle.py) | `    1`<br>`  1 2`<br>`1 2 3` |
| **26** | Number Pyramid | Number | [`NumberPyramid.py`](./Number-Pattern/NumberPyramid.py) | `  1`<br>` 1 2`<br>`1 2 3` |
| **27** | Palindrome Number Pyramid | Number | [`PalindromeNumberPyramid.py`](./Number-Pattern/PalindromeNumberPyramid.py) | `    1`<br>`  1 2 1`<br>`1 2 3 2 1` |
| **28** | Floyd's Triangle | Number | [`FloydsTriangle.py`](./Number-Pattern/FloydsTriangle.py) | `1`<br>`2 3`<br>`4 5 6`<br>`7 8 9 10` |
| **29** | Pascal's Triangle | Number | [`PascalsTriangle.py`](./Number-Pattern/PascalsTriangle.py) | `   1`<br>`  1 1`<br>` 1 2 1`<br>`1 3 3 1` |
| **30** | Number Diamond | Number | [`NumberDiamond.py`](./Number-Pattern/NumberDiamond.py) | `  1`<br>` 1 2`<br>`1 2 3`<br>` 1 2`<br>`  1` |

---

## 🚀 How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/GOKUL05102003/Pattern-Programming.git
cd Pattern-Programming
```

### 2. Common Run Commands
Run any pattern script directly using Python:

```bash
# General Syntax:
python <folder-name>/<file-name>.py

# Examples:
python Star-Pattern/LeftSideTriangle.py
python Star-Pattern/LeftReverseTriangle.py
python Star-Pattern/LeftTriangleOutline.py
python Star-Pattern/LeftTriangleInvertedOutline.py
python Star-Pattern/RightSideTriangle.py
python Star-Pattern/RightInvertedTriangle.py
python Star-Pattern/RightTriangleOutline.py
python Star-Pattern/RightTriangleInvertedOutline.py
python Star-Pattern/CenterTriangle.py
python Star-Pattern/CenterInvertedTriangle.py
python Star-Pattern/CenterTriangleOutline.py
python Star-Pattern/CenterInvertedTriangleOutline.py
python Star-Pattern/DiamondPattern.py
python Star-Pattern/HollowDiamond.py
python Star-Pattern/HourglassPattern.py
python Star-Pattern/HollowHourglass.py
python Star-Pattern/SolidSquare.py
python Star-Pattern/HollowSquare.py
python Star-Pattern/RhombusPattern.py
python Star-Pattern/HollowRhombus.py
python Number-Pattern/NumberTriangle.py
python Number-Pattern/RepeatedNumberTriangle.py
python Number-Pattern/InvertedNumberTriangle.py
python Number-Pattern/ReverseNumberTriangle.py
python Number-Pattern/RightNumberTriangle.py
python Number-Pattern/NumberPyramid.py
python Number-Pattern/PalindromeNumberPyramid.py
python Number-Pattern/FloydsTriangle.py
python Number-Pattern/PascalsTriangle.py
python Number-Pattern/NumberDiamond.py
```

### 3. Provide Input
When prompted, enter the number of rows (e.g., `5`):
```text
Enter the no. of Rows: 5
```

---

## 💡 Logic Building Cheat Sheet

When solving any pattern problem, follow this 4-step framework:

1. **Rows (Outer Loop):** Count the total rows ($n$). Loop from `1` to `n` (or `n` down to `1` for reverse patterns).
2. **Spaces (Inner Loop 1):** Determine if spaces depend on the row index (e.g., $n - i$).
3. **Symbols / Values (Inner Loop 2):** Identify how characters change per line (e.g., boundary conditions `j == 1 or j == i or i == n` for outlines).
4. **New Line:** Print a line break after each row finishes printing.

---

## ⭐ Feedback & Support

- If you have any feedback, ideas, or suggestions, feel free to open an **Issue**!
- If you find this project helpful for your learning journey, please leave a **Star ⭐** to support the repository.

---

<div align="center">
  <sub>Made with ❤️ and Python. Happy Coding!</sub>
</div>
