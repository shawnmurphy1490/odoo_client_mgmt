# from odoo import models, fields, api


# class clients_documents(models.Model):
#     _name = 'clients_documents.clients_documents'
#     _description = 'clients_documents.clients_documents'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

