<div align="center">

<img src="docs/screenshots/wordmark.png" alt="CompoLearn" width="420">

### Inside your computer.

**A bilingual component atlas for learning how a PC works and teach its stuffs such as CPU, RAM, motherboard, and Storage.**
</div>

---

![CompoLearn home](docs/screenshots/hero.png)

## What it is

CompoLearn turns the four parts inside a computer into something you can actually see

## The four components

| | Component | What it does |
|---|---|---|
| **01** | **CPU** | Executes instructions |
| **02** | **RAM** | Holds active data |
| **03** | **Motherboard** | Connects components |
| **04** | **Storage** | Stores files |

![Component index](docs/screenshots/catalog.png)

## Look at it

<table>
<tr>
<td width="50%">

**Lesson view** — structure, function, and key points in one column.

<img src="docs/screenshots/lesson.png" alt="CPU lesson">

</td>
<td width="50%">

**Key parts** — numbered, clickable callouts on the illustration.

<img src="docs/screenshots/parts.png" alt="CPU key parts">

</td>
</tr>
<tr>
<td>

**Quiz** — five questions, instant feedback, saved locally.

<img src="docs/screenshots/quiz.png" alt="Quiz">

</td>
<td>

**On a phone** — the same app, one-handed.

<img src="docs/screenshots/mobile-home.png" alt="Mobile home">

</td>
</tr>
</table>

## Bilingual by design

Hardware names stay in English in both languages and the explanations follow the reader.

| English | Bahasa Indonesia |
|---|---|
| <img src="docs/screenshots/mobile-lesson.png" alt="English lesson on mobile" width="260"> | <img src="docs/screenshots/mobile-quiz-id.png" alt="Indonesian quiz on mobile" width="260"> |

## What's inside

- **Four lessons** — CPU, RAM, Motherboard, Storage, each with an illustrated anatomy view and a photo gallery.
- **Twenty quiz questions** — five per component, with explanations for every answer.
- **Local profiles** — results stay in the browser; no sign-in, no server, no tracking.
- **Authoring workflow** — draft, submit, and review lessons locally as Admin or Expert.
- **Offline-first** — the font, artwork, photos, and code are all embedded in one file.

## Run it

Open [`build/index.html`](build/index.html) in any modern browser. That's it.

```bash
git clone https://github.com/KikiProjecto/compolearn
cd compolearn
open build/index.html      # macOS
# start build/index.html  # Windows
```

## Design system

| Token | Value | Use |
|---|---|---|
| Canvas | `#101113` | Page background |
| Surface | `#1D1F23` | Cards, panels |
| Raised | `#292C31` | Buttons, chips |
| Ink | `#F7F7F9` | Primary text |
| Muted | `#B4B6BF` | Secondary text |
| Accent | `#FF874F` | Brand orange, actions |
| Positive | `#85DEC1` | Correct answers |
| Negative | `#FFA29B` | Incorrect answers |
| Violet | `#C3B5F0` | Secondary accent |

Typeface: **Geist**, embedded. Radius: 24px cards, 50% round controls. Every interactive target is at least 44×44 px.

## Credits

Artwork, illustrations, and interface by the CompoLearn project. Photo credits and licenses are listed in [`build/Credits.md`](build/Credits.md) and shown in-app alongside each image.

<div align="center">

<img src="CompoLearn-logo.png" alt="CompoLearn mark" width="72">

</div>
