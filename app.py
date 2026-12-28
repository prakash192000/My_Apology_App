from pathlib import Path

import streamlit as st


ROOT = Path(__file__).parent
LETTER_DIR = ROOT / "letter_pages"
SUPPORTED_IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".webp"}

st.set_page_config(
    page_title="A Note From Me",
    page_icon="💌",
    layout="centered",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
      .stApp { background: linear-gradient(145deg, #fff9f5 0%, #f9eeeb 54%, #f5e5e2 100%); color: #422d32; }
      [data-testid="stHeader"] { background: transparent; }
      [data-testid="stSidebar"] { background: #fffaf8; border-right: 1px solid #f1ded9; }
      h1, h2, h3 { font-family: 'Playfair Display', Georgia, serif !important; color: #5a303c; }
      p, div, label { font-family: 'DM Sans', sans-serif; }
      .hero { min-height: 68vh; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 2rem 1rem; }
      .hero-kicker { color: #a15b69; font-size: .82rem; letter-spacing: .22em; text-transform: uppercase; margin-bottom: 1rem; }
      .hero-title { color: #612f3d; font-family: 'Playfair Display', Georgia, serif; font-size: clamp(4.5rem, 13vw, 8rem); line-height: .98; font-weight: 700; letter-spacing: -.055em; }
      .hero-heart { color: #c77d83; font-size: 2rem; margin-top: 1.2rem; }
      .hero-note { max-width: 30rem; color: #755b60; font-size: 1.1rem; line-height: 1.75; margin-top: 1rem; }
      .page-caption { text-align: center; color: #886a70; font-size: .95rem; margin: .25rem 0 1.25rem; }
      .empty-card { background: #fffaf8; border: 1px solid #f0dcd7; border-radius: 18px; padding: 1.5rem; color: #765c61; }
    </style>
    """,
    unsafe_allow_html=True,
)


def home_page() -> None:
    st.markdown(
        """
        <main class="hero">
          <div class="hero-kicker">A little note from me</div>
          <div class="hero-title">I'm sorry</div>
          <div class="hero-heart">♥</div>
          <div class="hero-note">I made this just for you. Whenever you're ready, my letter is here.</div>
        </main>
        """,
        unsafe_allow_html=True,
    )


def letter_page(image_path: Path, page_number: int) -> None:
    st.title(f"My letter · {page_number:02d}")
    st.markdown('<div class="page-caption">A page, written from the heart.</div>', unsafe_allow_html=True)
    st.image(str(image_path), use_container_width=True)


LETTER_DIR.mkdir(exist_ok=True)
images = sorted(
    (path for path in LETTER_DIR.iterdir() if path.is_file() and path.suffix.lower() in SUPPORTED_IMAGE_TYPES),
    key=lambda path: (0, int(path.stem)) if path.stem.isdigit() else (1, path.name.casefold()),
)

pages = [st.Page(home_page, title="Home", icon="🏠", default=True)]
pages.extend(
    st.Page(
        lambda image_path=image_path, page_number=page_number: letter_page(image_path, page_number),
        title=f"Letter · {page_number:02d}",
        url_path=f"letter-{page_number:02d}",
        icon="💌",
    )
    for page_number, image_path in enumerate(images, start=1)
)

navigation = st.navigation(pages, position="sidebar")
navigation.run()

if not images:
    st.sidebar.caption("Your letter pages will show here once the photos are added.")
