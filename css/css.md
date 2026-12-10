# CSS: Style Your First Website

## 1. What are HTML and CSS?

HTML describes the structure and content of a webpage: headings, paragraphs, links and sections. CSS (Cascading Style Sheets) controls its appearance: colors, spacing, fonts and layout. Python can provide the logic behind a website; CSS does not replace Python.

Think about our RPG characters from the classes lesson: HTML describes a character's name, health and attack. CSS makes that information look like a character card. A CSS class is a label on HTML elements, not the same thing as a Python class.

Today you will turn a plain Hero Academy page into a game-themed website. The HTML is already written; your job is to design it.

## 2. Setup (5 minutes)

Open this folder in VS Code. Open [index.html](index.html) in your browser (double-click it in File Explorer, or use VS Code Live Server if installed). Keep [styles.css](styles.css) open in VS Code.

The HTML contains this line inside its head:

```html
<link rel="stylesheet" href="styles.css">
```

This tells the browser where to find the CSS file. No Python, packages or server are required. Save the CSS file (Ctrl+S on Windows, Cmd+S on Mac), then refresh the browser after every change.

### Option A — Open the HTML directly (simplest)

From the `practice/exercises/css` folder in Windows PowerShell:

```powershell
Start-Process .\index.html
```

### Option B — Run a local development server

From the repository root, first enter the CSS lesson folder:

```bash
cd practice/exercises/css
```

If you are already in that folder, skip the `cd` command. Then run:

```bash
python -m http.server 5500 --bind 127.0.0.1
```

Keep the terminal running and open these URLs in your browser:

| Page | URL |
| --- | --- |
| Student activity | http://127.0.0.1:5500/ |
| Completed solution | http://127.0.0.1:5500/solution/ |
| Homework | http://127.0.0.1:5500/homework/ |
| Homework solution | http://127.0.0.1:5500/homework/solution/ |

The server serves the current folder, so do not append `practice/exercises/css/` to these URLs. Save `styles.css` and refresh the browser after every change. Stop the server with Ctrl+C when finished.

If port 5500 is unavailable, try 5501 and use the same port in the browser. If you get a 404, check that the terminal is in the CSS folder and that `index.html` exists. You can also explicitly set the server directory from the repository root with `python -m http.server 5500 --bind 127.0.0.1 --directory practice/exercises/css`.

## 3. CSS syntax

```css
p {
    color: blue;
    font-size: 18px;
}
```

- `p` is the selector: which HTML elements should change?
- `color` is a property: what should change?
- `blue` is the value: how should it change?
- A colon separates the property and value; a semicolon ends the declaration.
- Curly braces contain the declarations.

Try predicting the result before refreshing the page. The examples in this guide are separate demonstrations; write your own mission rules inside styles.css.

## Mission 1 — Colors and fonts (5 minutes)

A tag selector matches elements by tag name.

```css
body {
    background-color: lightyellow;
    color: darkblue;
    font-family: Arial, sans-serif;
}
```

In the existing body rule in styles.css:
1. Give the page a light background color.
2. Set a dark text color and a readable font.
3. Set margin to 0 to remove the browser's default outer gap.

Checkpoint: The entire page changes color and font. Try another background color and see what happens. A hex color such as #eef2ff is another way to specify a color.

## Mission 2 — Headings and the header (5 minutes)

```css
h2 {
    font-size: 24px;
    text-align: center;
}
```

An HTML element can also have a class attribute:

```html
<header class="page-header">
```

CSS uses a dot to select a class: `.page-header`.

Tasks:
1. Set h1 font-size to 36px.
2. In .page-header, choose a dark background and white text.
3. Center the header text using text-align.
4. Give the header padding of 24px (space inside it).

Checkpoint: Only the top header has the dark background, and the main title is larger.

## Mission 3 — The box model (10 minutes)

Every element is a rectangular box.

```text
+-------------- margin (outside) --------------+
| +------------- border ---------------------+ |
| | +----------- padding -----------------+ | |
| | |             content                 | | |
| | +-------------------------------------+ | |
| +-----------------------------------------+ |
+----------------------------------------------+
```

- Content: the text or image.
- Padding: space inside the border.
- Border: a line around the element.
- Margin: space outside the border.

Example:
```css
.example {
    padding: 12px;
    border: 2px solid black;
    margin: 16px;
    border-radius: 8px;
}
```

Tasks: Inside .hero-card, set background-color to white, padding to 20px, a 2px solid border, border-radius to 12px, and width to 220px. Set box-sizing to border-box so width includes padding and border.

Checkpoint: All three heroes look like separate cards. They still stack vertically. Change padding from 20px to 0, observe the difference, and change it back.

## Mission 4 — Classes and IDs (5 minutes)

Compare these selectors:

| Selector | Matches |
| --- | --- |
| p | Every paragraph |
| .role | Every element with class="role" |
| #training | The element with id="training" |

A class can be reused across elements. An ID should identify one element on a page. CSS selectors can overlap; the cascade determines the winning declaration. For now, keep your selectors simple.

Tasks:
1. Give .role a different text color and font-weight: bold.
2. Give #training a white background, 20px padding, 12px rounded corners and 20px margin.

Checkpoint: Only the role labels become bold; the training section has its own style.

## Mission 5 — Flexbox (10 minutes)

Flexbox arranges children inside a parent. In the HTML, .hero-list is the parent and the three .hero-card elements are its children.

```css
.example-container {
    display: flex;
    gap: 12px;
}
```

Tasks: Set display: flex on .hero-list, add a 16px gap, center the cards with justify-content: center, allow them to wrap with flex-wrap: wrap, and add 24px padding.

Checkpoint: Cards appear side by side when the window is wide enough and wrap onto another line when it gets narrow. Try justify-content: space-between, then restore center. Notice how the parent controls the children's arrangement.

## Mission 6 — Interactive styling (10 minutes)

A pseudo-class styles an element in a particular state, for example while the mouse is over it.

```css
.example:hover {
    background-color: navy;
}
```

Tasks:
1. In .hero-link, set display: inline-block, a dark background color, white text, padding and rounded corners.
2. Remove the underline using text-decoration: none (the colored shape makes the link recognizable).
3. In the provided .hero-link:hover and .hero-link:focus-visible rule, use a different dark background.

Checkpoint: Hover over a Training tips link; its color changes. Press Tab until a link has keyboard focus. Press Enter or click it to jump to the training section. CSS changes the appearance; the HTML link provides the navigation. You do not need JavaScript.

## Mission 7 — Finish and personalize (5 minutes)

Center the footer text and give it some padding. Choose your own accent color. Make sure text is readable against its background.

Bonus: Add a fourth hero by copying an article in the HTML and changing its name and stats. Notice that .hero-card and .role automatically style the new hero. Try adding a subtle box-shadow to the cards.

Optional responsive challenge:
```css
@media (max-width: 500px) {
    .hero-list {
        flex-direction: column;
        align-items: center;
    }
}
```
This rule only applies when the browser viewport is 500px wide or less. Resize the browser to test it. For extra practice, make the cards fit the available width on narrow screens.

## Debugging checklist

- Is styles.css in the same folder as index.html?
- Did you save and refresh?
- Did you use a dot for a class and a hash for an ID?
- Are the property names spelled correctly?
- Do the braces, colons and semicolons match?
- Right-click an element and choose Inspect to see its CSS rules.

## Quick checks

1. What is the difference between HTML and CSS?
2. How do you select all elements with class="hero-card"?
3. What is the difference between padding and margin?
4. Which element gets display: flex: the parent or each child?
5. What does :hover do?

## Homework and solutions

Complete [homework.md](homework.md) using the files in the homework folder. Try the missions yourself before opening the answer folder.

Teacher: [completed Hero Academy](solution/index.html) and [solution CSS](solution/styles.css). The homework has its own answer in [homework/solution](homework/solution/index.html). These are example solutions, not the only correct designs.
