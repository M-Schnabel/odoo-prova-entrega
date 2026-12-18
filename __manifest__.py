# -*- coding: utf-8 -*-
{
    'name': 'Test Module',
    'version': '20.0.1.0.0',
    'category': 'Tools',
    'summary': 'App mínima per provar el cicle de desenvolupament Odoo 20',
    'description': """
App de prova amb el patró bàsic d'un mòdul Odoo 20:
model + permisos + vistes (llista/formulari) + menú + botó d'acció.
    """,
    'author': 'Martí Schnabel',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'views/views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
