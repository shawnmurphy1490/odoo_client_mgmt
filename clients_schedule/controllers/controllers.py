# from odoo import http


# class ClientsSchedule(http.Controller):
#     @http.route('/clients_schedule/clients_schedule', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/clients_schedule/clients_schedule/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('clients_schedule.listing', {
#             'root': '/clients_schedule/clients_schedule',
#             'objects': http.request.env['clients_schedule.clients_schedule'].search([]),
#         })

#     @http.route('/clients_schedule/clients_schedule/objects/<model("clients_schedule.clients_schedule"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('clients_schedule.object', {
#             'object': obj
#         })

