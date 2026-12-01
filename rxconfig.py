import reflex as rx

config = rx.Config(
    app_name="MakiBot_docs",
    plugins=[
        rx.plugins.RadixThemesPlugin(),
        rx.plugins.SitemapPlugin(),
    ],
)
