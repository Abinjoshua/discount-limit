# -*- coding: utf-8 -*-
from odoo import models
from odoo.exceptions import ValidationError


class SalesOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        print(self.amount_undiscounted)
        print('hello')
        demo = self.env['ir.config_parameter'].sudo().get_param('sale_limit.is_discount_limit')
        month = self.env['ir.config_parameter'].sudo().get_param('sale_limit.month')
        dis_limit = self.env['ir.config_parameter'].sudo().get_param('sale_limit.discount_limit')
        tot_amount = sum(self.env['sale.order'].search([('state','=','sale'),
                                                    ('date_order.month_number','=',month),]).mapped('amount_total'))

        if demo == 'True':
            if month and dis_limit:
                if int(month) == self.date_order.month:
                    if tot_amount < float(dis_limit):
                        self.write({'state': 'sale'})
                    else:
                        raise ValidationError(f"Limit amount exceeded{dis_limit}")
                else:
                    self.write({'state': 'sale'})
        else:
            self.write({'state': 'sale'})