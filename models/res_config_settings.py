# -*- coding: utf-8 -*-
from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    is_discount_limit = fields.Boolean(string='Discount limit',
                                       config_parameter='sale_limit.is_discount_limit',
                                       help='Check this field for enabling discount limit')
    discount_limit = fields.Float(string='Limit amount',
                                  config_parameter='sale_limit.discount_limit',
                                  help='The discount limit amount in percentage ')
    month = fields.Selection([('1', 'January'),('2', 'February'),('3', 'March'),('4', 'April'),('5','May'),
                              ('6', 'June'),('7', 'July'),('8', 'August'),('9', 'September'),('10','October')
                              ,('11', 'November'),('12','December')],
                             config_parameter='sale_limit.month',)
