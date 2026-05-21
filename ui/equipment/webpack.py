from invenio_assets.webpack import WebpackThemeBundle

theme = WebpackThemeBundle(
    __name__,
    ".",
    default="semantic-ui",
    themes={
        "semantic-ui": dict(
            entry={
                "equipment_search": "./js/equipment/search/index.js",
                "equipment_deposit_form": "./js/equipment/forms/index.js",
            },
            dependencies={},
            devDependencies={},
            aliases={
                "@js/equipment": "./js/equipment"
            },
        )
    },
)
