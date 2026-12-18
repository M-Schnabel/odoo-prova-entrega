# -*- coding: utf-8 -*-
from odoo import fields, models


class TestModule(models.Model):
    _name = 'test.module'
    _description = 'Registre de prova'
    _order = 'name'

    name = fields.Char(string='Nom', required=True)
    description = fields.Text(string='Descripció')
    priority = fields.Selection(
        selection=[('0', 'Baixa'), ('1', 'Normal'), ('2', 'Alta')],
        string='Prioritat',
        default='1',
        required=True,
    )
    done = fields.Boolean(string='Fet', default=False)
    date = fields.Date(string='Data')

    def action_toggle_done(self):
        for rec in self:
            rec.done = not rec.done
        return True
