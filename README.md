# And somehow it turned interesting..

A portrait drawn only with the digits 0-9.
Every number takes its colour from the photo, so the face keeps its real tone.
Near-black parts stay empty, so the face sits on black.

## The live page

Open `index.html` in a browser, or use the GitHub Pages link.

- **detail** slider: change how many numbers fill the screen.
- **change photo**: use another picture from your phone or computer.
- **save picture**: download the number picture as a PNG.

The page loads `photo.jpg` by default, so replace that file to change the face.

## Make a still picture with Python

```bash
pip install pillow
python make_numbers.py photo.jpg numbers.png
```

Options:

- `--cols 220` more detail, more numbers across
- `--cell 8` smaller digits

## Put it on GitHub Pages

1. Make a public repository on GitHub.
2. Upload `index.html`, `photo.jpg` and `make_numbers.py`.
3. Settings, Pages, Branch `main`, folder `/ (root)`, Save.
4. The link is `https://<your-username>.github.io/<repo-name>/`.
