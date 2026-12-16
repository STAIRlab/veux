# Configuration file for the Sphinx documentation builder.
#
from pathlib import Path
project = 'veux'
copyright = '2026, STAIRLab'
author = 'STAIRLab'
description = "Interactive and shareable visualization engine for Xara and OpenSees/OpenSeesPy."
version = '0.0.47'
release = '0.0.47'

# -- General configuration ---------------------------------------------------

extensions = [
    "myst_nb",
    "myst_sphinx_gallery",
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    # "autoapi.extension",
#   "myst_parser",
    "sphinx_copybutton",
    "sphinx.ext.mathjax",
    "sphinx.ext.githubpages",
    "sphinx_sitemap",
    "sphinx_design"
]

nb_execution_mode = "off"
nb_execution_excludepatterns = ['*']
myst_enable_extensions = [
    "dollarmath",
    "attrs_inline",
    "html_image",
]
# autoapi_dirs = ['../src/mdof']


templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']


source_suffix = '.rst'
root_doc = 'index'
language = 'en'

# -- Options for HTML output -------------------------------------------------
sitemap_url_scheme = "{link}"
sitemap_excludes = ["index.html", "search.html", "genindex.html", "py-modindex.html"]
html_extra_path = ["robots.txt", "_icons"]
html_baseurl = "https://veux.io/"
html_title = project
html_theme = "pydata_sphinx_theme"
html_static_path = ['_static']
html_css_files = [
    'css/home-css/'+str(file.name) for file in (Path(__file__).parents[0]/"_static/css/home-css/").glob("vars*.css")
] + [
     'css/css/'+str(file.name) for file in (Path(__file__).parents[0]/"_static/css/css/").glob("*.css")
] + [
    "css/veux.css",
]
html_additional_pages = {'index': 'home.html'}
g = "https://gallery.stairlab.io"
html_context = {
    "description": description,
    "examples": [
    ],
    **globals()
}
html_show_sphinx = False
html_show_sourcelink = False
html_theme_options = {
    "github_url": f"https://github.com/stairlab/{project}",
    "analytics": {"google_analytics_id": "G-7RVV06EVNB"},
#   "footer_items": [], #["copyright", "sphinx-version"],
       "logo": {
        #   "text": "veux",
        "alt_text": "Veux Documentation - Home",
        "image_light": "_static/images/veux.svg",
        "image_dark":  "_static/images/veux.svg",
       }
}

autodoc_member_order = 'bysource'


html_static_path = ["_static"]

def _add_examples(app, pagename, templatename, context, doctree):
    if templatename == "home.html":
        context["home_social_image"] = app.config.html_baseurl + "_static/images/suv.png"
        context["home_image_alt"] = "Finite element model of an SUV rendered with Veux"
        context["examples"] = [
            {"title": "Stresses",      "link": "https://xara.dev/examples/plane/plane-2001.html",     "image": "../_static/images/gallery/Example6.png", "description": "Render stress distributions in continuum models."},
            # {"title": "Frames",      "link": f"{g}/examples/portal-moments/",     "image": "../_static/images/gallery/moments.png", "description": "Render structural models with extruded sections."},
            {"title": "Sections",    "link": "https://xara.dev/examples/sections/fiber-0004.html",     "image": "../_static/images/gallery/fiber-0004.png", "description": "Visualize structural cross sections."},
            # {"title": "Detailing",   "link": f"{g}/examples/example7/",     "image": "../_static/images/gallery/ShellFrame.png", "description": "."},
            {"title": "Animations",  "link": "https://xara.dev/examples/frames/frame-1001.html",  "image": "../_static/images/gallery/ShellCircle-576x324.webp", "description": "Animate finite deformations in constrained members like beams and shells."},
            # {"title": "Versatility",     "link": f"{g}/examples/cablestayed/",  "image": "../_static/images/gallery/CableStayed02-576x324.webp", "description": "Import models from commercial platforms like ABAQUS."},
#           {"title": "Motions",     "link": f"{g}/examples/framehelix/",  "image": "../_static/images/gallery/sign-light-2800x2558.webp", "description": "Coming soon."},
#           {"title": "Interoperability", "link": f"{g}/examples/cablestayed/",  "image": "../_static/images/gallery/CableStayed02-576x324.webp", "description": "Coming soon."},
        ]

def _add_css(app, pagename, templatename, context, doctree):
    if pagename == "dontaddonthispage":
        return

    app.add_css_file("veux.css")

def _add_sitemap_homepage(app, exception):
    # Both index.rst and home.html generate index.html. List the root just once.
    if exception or app.builder.name != "html":
        return
    sitemap = Path(app.outdir) / app.config.sitemap_filename
    if sitemap.is_file():
        xml = sitemap.read_text(encoding="utf-8")
        home = f"<url><loc>{app.config.html_baseurl}</loc></url>"
        sitemap.write_text(xml.replace("</urlset>", home + "</urlset>"), encoding="utf-8")


def setup(app):
    app.connect("build-finished",    _add_sitemap_homepage, priority=800)
    app.connect("html-page-context", _add_css)
    app.connect("html-page-context", _add_examples)


# -- Gallery -----------------------------------------------------------------
# Notebooks under gallery/ are copied by myst_sphinx_gallery into examples/,
# which is generated at build time and not tracked. To remove the gallery,
# delete this block, gallery.rst, gallery/, and the entry in index.rst.
from myst_sphinx_gallery import GalleryConfig, generate_gallery

exclude_patterns.append("gallery")

generate_gallery(
    GalleryConfig(
        examples_dirs="gallery",
        gallery_dirs="examples",
        root_dir=Path(__file__).resolve().parent,
        notebook_thumbnail_strategy="markdown",
        thumbnail_strategy="first",
        target_prefix="",
        remove_thumbnail_after_build=False,
    )
)
