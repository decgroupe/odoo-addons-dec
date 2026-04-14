{
    "name": "Manufacturing Bom Replace Components",
    "version": "18.0.1.0.0",
    "license": "AGPL-3",
    "author": "DEC",
    "website": "https://decgroupe.com",
    "depends": [
        "mrp_bom_track_components",
        "queue_job",
        "web_base_view",
    ],
    "data": [
        "views/bom_template.xml",
        "wizard/replace_bom_components.xml",
        "security/ir.model.access.csv",
    ],
    "installable": True,
}
