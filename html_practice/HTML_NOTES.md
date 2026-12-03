# HTML Notes — Lesson 1

**Student:** Alex  
**Goal:** Learn how to structure webpages using HTML.

## 1. What is HTML?

HTML stands for **HyperText Markup Language**. It describes the structure and meaning of content on a webpage. A browser reads HTML and displays the page.

HTML is a markup language, not a general-purpose programming language like Python.

| Technology | Responsibility |
|---|---|
| HTML | Structure and content |
| CSS | Appearance and layout |
| JavaScript | Interactivity and behavior |
| Python | Backend logic and data processing |

## 2. Your first webpage

Create `index.html` in VS Code. Save it, then open it in your browser by double-clicking the file. Refresh the browser after saving changes.

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My First Website</title>
</head>
<body>
    <h1>Hello, world!</h1>
    <p>This is my first webpage.</p>
</body>
</html>
```

| Part | Purpose |
|---|---|
| `<!DOCTYPE html>` | Tells the browser to use modern HTML |
| `<html>` | Contains the entire document |
| `<head>` | Contains information about the page |
| `<title>` | Sets the browser tab title |
| `<body>` | Contains visible page content |

## 3. Tags, elements and attributes

```html
<p>Hello, Alex!</p>
```

`<p>` is the opening tag, `</p>` is the closing tag, and the text between them is the content. Together they form an element.

Attributes provide extra information:

```html
<a href="https://example.com">Visit a website</a>
```

Here, `href` is an attribute that tells the browser where the link goes.

## 4. Headings and paragraphs

```html
<h1>My Adventure</h1>
<h2>Chapter One</h2>
<h3>The Forest</h3>
<p>Our hero enters a mysterious forest.</p>
<p><strong>Warning:</strong> A monster is nearby!</p>
<p>It is <em>very</em> dark.</p>
```

Headings range from `h1` to `h6`. Use them in logical order to organize content. `strong` marks important text; `em` adds emphasis.

## 5. Lists

An unordered list uses bullets. An ordered list uses numbers.

```html
<ul>
    <li>Sword</li>
    <li>Shield</li>
</ul>
<ol>
    <li>Create a character</li>
    <li>Explore the forest</li>
</ol>
```

Unlike a Python list, an HTML list describes content for display.

## 6. Links and images

```html
<a href="https://pokeapi.co/">PokéAPI</a>
<a href="about.html">About this website</a>
<img src="images/hero.png" alt="A hero holding a sword" width="200">
```

- `href`: destination of a link.
- `src`: location of an image.
- `alt`: meaningful text describing the image for accessibility or when it cannot load.
- `width`: displayed image width in pixels.

The local image must exist at the specified path. The `img` element has no closing tag.

## 7. Tables

Tables organize related data into rows and columns.

```html
<table>
    <caption>Hero statistics</caption>
    <tr>
        <th scope="col">Statistic</th>
        <th scope="col">Value</th>
    </tr>
    <tr>
        <td>Health</td>
        <td>100</td>
    </tr>
</table>
```

`tr` means table row, `th` means header cell, and `td` means data cell. Borders and colors can be added later using CSS.

## 8. Containers and semantic HTML

```html
<header>
    <h1>The Lost Kingdom</h1>
</header>
<main>
    <section>
        <h2>Character</h2>
        <div>
            <p>Health: 100</p>
            <p>Gold: 10</p>
        </div>
    </section>
</main>
<footer>
    <p>Created by Alex</p>
</footer>
```

Semantic elements describe the purpose of content. `div` is a generic container. Indent nested elements to make the structure easier to read.

## 9. Inputs, buttons and forms

```html
<form>
    <label for="hero">Hero name:</label>
    <input id="hero" name="hero" type="text" required>
    <button type="submit">Submit</button>
</form>
```

The label's `for` matches the input's `id`. The `name` identifies the submitted value. `required` asks the browser to check that the field is filled in.

A form can submit data using built-in browser behavior, but this example has no backend to process it. A button with `type="button"` does nothing by itself unless behavior is added.

## 10. Comments and debugging

```html
<!-- This comment is not displayed on the webpage. -->
```

If something looks wrong, save and refresh, check spelling, closing tags, nesting and file paths. Browsers sometimes display broken HTML anyway, so a visible page is not proof that the markup is correct. Right-click and choose Inspect to explore the page's elements.

## 11. Connecting HTML to APIs

In the Pokémon Explorer, Python sends a request and reads JSON. HTML can display Pokémon information, but HTML alone does not fetch JSON and turn it into dynamic page content. Later, JavaScript or a Python backend can do that work.

## Quick reference

| Element | Purpose |
|---|---|
| `h1`–`h6` | Headings |
| `p` | Paragraph |
| `a` | Link |
| `img` | Image |
| `ul`, `ol`, `li` | Lists and list items |
| `table`, `tr`, `th`, `td` | Tabular data |
| `div`, `section` | Group content |
| `header`, `main`, `footer` | Page regions |
| `form`, `label`, `input`, `button` | User input |

## Review questions

1. What does HTML stand for?
2. How is HTML different from Python?
3. What is the difference between `head` and `body`?
4. What is an attribute?
5. How do ordered and unordered lists differ?
6. Why should images have alternative text?
7. How do you link two local webpages?
8. Why do we indent nested elements?
9. How is a label connected to an input?
10. What will we need to make our Pokémon search dynamic?
