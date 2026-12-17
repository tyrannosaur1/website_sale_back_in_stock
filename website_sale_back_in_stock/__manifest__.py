# -*- coding: utf-8 -*-
{
    "name": "Odoo Back in Stock Notifications | Out of Stock Waitlist & Restock Alerts",
    "version": "20.0.1.0.0",
    "summary": "Turn sold-out Odoo product variants into a back-in-stock waitlist and email each subscriber once when the exact item is restocked.",
    "author": "ModForge",
    "license": "OPL-1",
    "category": "Website/Website",
    "depends": ["website_sale_stock", "mail"],
    "data": [
        "security/ir.access.csv",
        "data/mail_templates.xml",
        "data/ir_cron.xml",
        "views/stock_notification_views.xml",
        "views/website_views.xml",
        "views/templates.xml",
    ],
    "images": [
        "static/description/screenshot_1.png",
        "static/description/screenshot_2.png",
    ],
    "installable": True,
    "application": False,
    "assets": {
        "web.assets_frontend": [
            "website_sale_back_in_stock/static/src/css/back_in_stock.css",
        ],
    },
    "price": 39.0,
    "currency": "USD",
}
