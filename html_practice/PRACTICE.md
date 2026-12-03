# HTML Practice — Build Your First Website

**Developer:** Alex  
**Estimated time:** 60–90 minutes (continue unfinished work next lesson)

Use `HTML_NOTES.md` as a reference. Write the HTML yourself. Do not use CSS, JavaScript or a website template yet. Save and open each page in your browser as you work.

## Project structure

```text
html_practice/
├── HTML_NOTES.md
├── HTML_PRACTICE.md
├── practice_1.html
├── practice_2.html
├── practice_3.html
└── pokemon_website/
    ├── index.html
    ├── about.html
    └── images/
```

## Exercise 1 — About Me (10 minutes)

Create `practice_1.html` from an empty file.

- Set a browser tab title.
- Add a main heading and two paragraphs about yourself (use fictional details if preferred).
- Add a heading and an unordered list of three hobbies.
- Add an ordered list of three things you want to learn.
- Emphasize one important word and add an HTML comment.

**Check:** Does the tab title differ from the main heading? Are your lists displayed correctly?

## Exercise 2 — RPG Character Sheet (10–15 minutes)

Create `practice_2.html` for a hero from The Lost Kingdom.

- Add the hero's name as a heading and a short backstory.
- Add a table with columns for Statistic and Value.
- Include health (100), attack (15), gold (10), and level (1).
- Display three inventory items in a list.
- Add an image with meaningful alternative text. Use a local image you have permission to use.
- Add a link to `practice_1.html`.

**Check:** Does your link open the other page? Does the image load? Are the table headings and values in the correct columns?

## Exercise 3 — Character Creation Form (10–15 minutes)

Create `practice_3.html` with a form for a new RPG character.

- A labeled text field for the hero's name.
- A labeled number field for the hero's starting level.
- A labeled text field for the hero's class.
- Make the name required.
- Add a submit button.
- Add a link back to the character sheet.

**Experiment:** Try submitting without entering a name. What happens? Why does submitting a valid form not create a real Python Player object?

## Main project — Pokémon Explorer Website (25–40 minutes)

Your mission is to create a static website inspired by the Python Pokémon Explorer you built earlier. You are the developer: decide which HTML elements to use and how to organize them.

### Part A — Homepage

Create `pokemon_website/index.html` with:

- A descriptive browser tab title.
- A header containing the website name.
- Navigation linking to the About page and PokéAPI (https://pokeapi.co/).
- A main content area with a welcome paragraph.
- A labeled search input and a Search button. Use a non-submitting button for now.
- Two separate Pokémon profile sections. Each must contain a name, image, type, height, weight, abilities and battle statistics table.
- A footer with a project credit.

Use this sample data for your profiles:

| Statistic | Pikachu | Bulbasaur |
|---|---|---|
| Type | Electric | Grass, Poison |
| Height | 0.4 m | 0.7 m |
| Weight | 6 kg | 6.9 kg |
| Abilities | Static, Lightning Rod | Overgrow, Chlorophyll |
| HP | 35 | 45 |
| Attack | 55 | 49 |
| Defense | 40 | 49 |
| Speed | 90 | 45 |

Use local images you have permission to use. The search button is a visual placeholder: live searching comes in a later lesson.

### Part B — About page

Create `pokemon_website/about.html` with a heading, an explanation of your project, a list of technologies you plan to learn, and a link back to the homepage. Explain how your Python Pokémon Explorer gets its information from an API.

### Part C — Test your website

- [ ] Both pages open in a browser.
- [ ] Each page has a meaningful tab title.
- [ ] Navigation works in both directions.
- [ ] Images load and have alternative text.
- [ ] Both Pokémon profiles have complete statistics.
- [ ] Search input has a connected label.
- [ ] Tags are properly nested and indentation is consistent.
- [ ] No CSS or JavaScript is required.

## Bonus challenges

1. Add a third Pokémon using information from the PokéAPI endpoint in your browser.
2. Create a separate `favorites.html` page and link it from the homepage.
3. Research the `select` and `option` elements and create a Pokémon type dropdown.
4. Research `details` and `summary` and create an expandable abilities section.
5. Inspect your page using browser developer tools and identify its header, main content and footer.

## Final reflection

Explain to your instructor:

- What is the difference between HTML and Python?
- Why do we separate pages into different files?
- How do HTML attributes work?
- Why doesn't the search button retrieve Pokémon yet?
- What would CSS and JavaScript add to your website?

**Definition of done:** You can demonstrate your website and explain the purpose of the HTML elements you used. You do not need to make it look beautiful yet. Focus on correct structure.
