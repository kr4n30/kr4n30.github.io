"""Generate the Spanish and English portfolio homepages using only Python's standard library."""

import json
from html import escape
from pathlib import Path
from string import Template

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
FOOTER_PATHS = (
    "/vandalz/privacidad/",
    "/vandalz/terminos/",
    "/vandalz/normas/",
    "/vandalz/eliminar-cuenta/",
    "/aviso-legal/",
)


def render_page(page, card, nav, catalog, lang):
    copy = catalog["copy"][lang]
    prefix = "/en" if lang == "en" else ""
    other_lang, other_home, other_label = (
        ("es", "/", "Español") if lang == "en" else ("en", "/en/", "English")
    )
    cards = []
    for project in catalog["projects"]:
        fields = {
            **project[lang],
            **{key: project[key] for key in ("name", "image", "width", "height")},
            "view": copy["view"],
        }
        cards.append(card.substitute({key: escape(str(value)) for key, value in fields.items()}))

    areas = [
        f"      <li><h3>{escape(title)}</h3><p>{escape(description)}</p></li>"
        for title, description in copy["areas"]
    ]
    footer = [
        f'<a href="{prefix}{path}">{escape(label)}</a>'
        for path, label in zip(
            (*FOOTER_PATHS, "/contacto/"), (*copy["footer"], copy["contact"])
        )
    ]
    footer.append(f'<a href="{prefix}/aviso-legal/#s5" data-cookie-settings>Cookies</a>')
    return page.substitute(
        {key: escape(value) for key, value in copy.items() if isinstance(value, str)},
        lang=lang,
        prefix=prefix,
        other_lang=other_lang,
        other_home=other_home,
        other_label=other_label,
        nav_links=nav.substitute(
            projects=escape(copy["projects"]),
            contact=escape(copy["contact"]),
            prefix=prefix,
            other_home=other_home,
            other_lang=other_lang,
            other_label=other_label,
            other_flag="es" if lang == "en" else "gb",
        ),
        heading=" ".join(f"<span>{escape(line)}</span>" for line in copy["heading"]),
        cards="\n".join(cards),
        areas="\n".join(areas),
        footer="\n    ".join(footer),
    )


def main():
    catalog = json.loads((SOURCE / "portfolio.json").read_text(encoding="utf-8"))
    page = Template((SOURCE / "portfolio.html").read_text(encoding="utf-8"))
    card = Template((SOURCE / "portfolio-card.html").read_text(encoding="utf-8").rstrip("\n"))
    nav = Template((SOURCE / "portfolio-nav.html").read_text(encoding="utf-8").rstrip("\n"))
    pages = {
        ROOT / "index.html": render_page(page, card, nav, catalog, "es"),
        ROOT / "en" / "index.html": render_page(page, card, nav, catalog, "en"),
    }
    for path, content in pages.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
