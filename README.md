# Wasen

**A small game: your notes rain on the water, and their rings push the boat.**

![A night sea: a boatman, rocks, floating lanterns, a capybara with a yuzu on its head, and a torii standing in the water](docs/night.png)

A *wasen* (和船) is a traditional Japanese wooden boat. You can't steer this one. You play notes; each falls as a drop, and its
ring pushes the boat away. Pick up the lanterns, miss the rocks and pass
between the posts of the torii, where he hangs what he has brought, on five shores. Then the
whole way plays back as the piece you played.

Part of **[the Tessera family](https://rastapopolix.github.io/)**, free instruments for the M-VAVE FM-1. Not sure which one? [Pick by what you want to do](https://rastapopolix.github.io/#pick).

**In development: a first version.** It runs in a browser, on a computer or a phone. Nothing to install: **[play it here](https://rastapopolix.github.io/wasen/)**.

## Play

- **The keys are the water.** Three rows of letters: the top row is far, the bottom row near, left to right as they lie. Hold
  Shift for a louder note and a wider ring. On a phone, tap the water.
- **From an FM-1**, or any MIDI keyboard, press MIDI: the black keys are the far water, the white keys the near, low to high from
  left to right. A chord is one drop, all of it heard. In key bends what you play to the shore's scale; off, it plays what you
  play. Chrome, Edge or Firefox on a computer, or Chrome on Android; iPhones and iPads have no MIDI in the browser.
- **Behind him** sends him on; **above or below** turns him. Close drops push hardest.
- **Stop playing** and mist gathers round the rocks. **The clouds are the wind**, and it carries him.
- **The moon** (by day, the sun) is how far along the way he is.
- **Any name is a place:** type one, and its hills, rocks and lanterns are always the same. Share the name to share the water.

| Shore | |
| --- | --- |
| 1 | The crossing |
| 2 | A curious capybara, which swims to your last note |
| 3 | Wind, which turns |
| 4 | Echo: every drop falls twice |
| 5 | Still water: fourteen notes, and no wind |

It follows your light or dark setting, or press **Day** or **Night** under the picture:

![The same sea by day, dark inks on paper](docs/day.png)

## Develop

    python3 build.py    index.html, from src/page.html and Tessera's face
    python3 test.py     plays it in a browser: every shore at sixteen places, the whole way, a phone (needs Playwright)
    python3 share.py    docs/share.png, the picture shown with a link to it

Change `src/page.html`, not `index.html`.

## Licence and credits

GPL-3.0-only. By Theo Dainis. Coded by Claude; designed with love and an obsessive attention to detail. The look, the pixel font (Tessera Mono), the inks, the landscape and the boat come from
[Tessera](https://github.com/Rastapopolix/tessera), firmware for the M-VAVE FM-1, which grew out of
[Melodee](https://github.com/keremimo/melodee) by keremimo and [Felucca](https://github.com/hugelton/Felucca) by Leo Kuroshita
(Hügelton Instruments). The capybara is [Carpincho](https://github.com/Rastapopolix/carpincho)'s.
