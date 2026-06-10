{
    "name": "AutoInfo Sign OCA",
    "version": "15.0.1.0.0",
    "summary": "Standalone fixes and operational enhancements for sign_oca",
    "category": "Tools",
    "author": "Dixmit, Odoo Community Association (OCA), Odoo S.A. and The Auto-Info Co., Ltd.",
    "maintainer": "The Auto-Info Co., Ltd.",
    "license": "AGPL-3",
    "depends": ["sign_oca", "mail", "bus"],
    "assets": {
        "web.assets_backend": [
            "autoinfo_sign_oca/static/src/js/systray_patch.js",
        ],
        "web.assets_qweb": [
            "autoinfo_sign_oca/static/src/xml/systray_patch.xml",
        ],
    },
    "post_init_hook": "post_init_hook",
    "data": [],
    "installable": True,
}
