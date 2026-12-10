# Econ 201 Final Study Tool

An interactive study page for the Econ 201 final. It covers every topic from the lecture slides, with key definitions, the slides themselves (including the in-class notes), practice MCQs, and every free-response question from the problem sets, the midterm and the practice problems. Each question links back to the slides that teach it.

Created by VK Nguyen. All course materials here are provided by Prof. Felipe Carrera.

## Use it

- **Online:** turn on GitHub Pages (Settings → Pages → Deploy from branch → `main` / root), then open `https://vknguyen-cmyk.github.io/studytool-econ201-final/`.
- **Locally:** run `python3 -m http.server` in this folder and open `http://localhost:8000`. Opening `index.html` straight from disk won't load the data, because browsers block `fetch()` on `file://`.

## Features

- **Topics** (34, grouped as micro before the midterm, micro after the midterm, and macro). Each topic has four tabs:
  - Definitions, each linked to its slide.
  - Every slide for the topic.
  - That topic's MCQs.
  - That topic's FRQs.
- **MCQ:** 131 practice questions written from the slides. The course materials have no multiple-choice questions, so these are extra practice. Each one shows its source slide after you answer. You can filter by part, topic, unanswered or missed, and shuffle.
- **FRQ:** 56 free-response questions cut directly from the problem sets, the midterm (with its proposed solution) and the practice problems. Each one shows:
  - Its topics.
  - "Review these slides" links.
  - The original handout page.
- Rate each topic 0–5 ★ and tick off FRQs you can solve. Outside the Claude artifact, this is saved in your browser only.
- "Quiz me" writes new questions only inside the Claude artifact. Here it shows the topic's practice MCQs.

## Files

| Path | Contents |
| --- | --- |
| `index.html` | The page |
| `data.json` | Topics, definitions, slide index, MCQs, FRQs |
| `sprites/` | Lecture slides, four per image |
| `frq/` | Each free-response question, cropped from the PDFs |
| `pages/`, `pdf/` | Problem sets, midterm and practice problems |
| `source/` | Build scripts (`topics.py` = topics and definitions, `mcq.py` = MCQs, `frq_map.py` = FRQ → topics and slides) |
