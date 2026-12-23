# amibbs_theme

A Jekyll theme that looks like an oldskool Amiga BBS: black screen,
ANSI colours, copper bars, a sysop status line, hotkey menus, a scrolltext,
CRT scanlines and NO CARRIER when you log off. It uses plain CSS and has
no plugins or Sass, so GitHub Pages' safe mode builds it.

## Using it

On GitHub Pages, as a remote theme:

```yaml
remote_theme: <owner>/amibbs_theme
plugins:
  - jekyll-remote-theme
```

`jekyll-remote-theme` downloads the theme without credentials, so the
theme's repository has to be public. A site that keeps it private can
vendor it as a git submodule and copy `_layouts`, `_includes` and `assets`
in, or build it as a gem:

```ruby
gem "amibbs_theme", git: "<url>"
```

```yaml
theme: amibbs_theme
```

## Layouts

| layout  | what it is                                                     |
| ------- | -------------------------------------------------------------- |
| default | the screen: status line, logo, menu, content, footer           |
| home    | `page` plus a "file area" listing `site.posts`                 |
| page    | content in a box, `page.title` as the box title                |
| post    | `page` plus the date and `page.author`                         |

## Configuration

Everything goes under `amibbs:` in `_config.yml`, and every setting is
optional:

```yaml
amibbs:
  sysop: Daniel
  node: 1
  baud: 14400
  software: /X 5.0          # "Running ..." in the footer
  footer: thingy.jp         # defaults to site.title
  file_area: File Area      # heading of the post list on `home`
  scrolltext: "greetz to ..."
  crt: true                 # scanlines; false turns them off
  goodbye: true             # [G]oodbye -> NO CARRIER; false removes it
  font_css: /assets/fonts/topaz.css
  menu:
    - { key: M, title: Main Menu, url: / }
    - { key: F, title: Files,     url: /files/ }
```

Each menu entry's `key` is a hotkey: pressing it on the page follows the
link, as on the BBS.

## The logo

Put your ASCII or ANSI art in `_includes/amibbs/logo.txt` in the site,
which replaces the theme's. It goes inside a `<pre>`, so escape `<`, `>`
and `&`, and colour runs with `<span class="a0">` to `a15`, the sixteen
ANSI colours (`a0`..`a7` dark, `a8`..`a15` bright). A `twinkle` span
twinkles, and a band of light sweeps across the whole logo now and then.

Draw the logo in plain characters, oldskool style (by hand, or start
from figlet's `graffiti` font), and `tools/bbslogo.py` colours it: it
shades the rows from white down to blue, escapes it, underlines it with
a rule that fades out at both ends and signs it.

```sh
tools/bbslogo.py art.txt --sig iNT > _includes/amibbs/logo.txt
tools/bbslogo.py art.txt --sig iNT --plain     # a look in the terminal
```

The logo is scaled to fit 80 columns on narrow screens; for a wider one,
set the column count in your CSS:

```css
.bbs-logo { --logo-cols: 96; }
```

## Fonts

The font stack asks for the Amiga Topaz and MicroKnight recreations first
and falls back to a monospace font. No font ships with the theme. To use
one, host the font in your site and point `font_css` at a stylesheet with
its `@font-face`, naming the family as in the stack (for example
`"Topaz a600a1200a400"`).

## Extending

`_includes/amibbs/head-custom.html` is empty and included at the end of
`<head>`: override it to add a stylesheet or meta tags.
