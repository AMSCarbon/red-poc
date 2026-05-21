from invenio_assets.webpack import WebpackThemeBundle

theme = WebpackThemeBundle(
    __name__,
    ".",
    default="semantic-ui",
    themes={
        "semantic-ui": dict(
            entry={
                "device_search": "./js/device/search/index.js",
                "device_deposit_form": "./js/device/forms/index.js",
            },
            dependencies={},
            devDependencies={},
            aliases={
                "@js/device": "./js/device"
            },
        )
    },
)
