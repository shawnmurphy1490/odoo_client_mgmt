# from odoo import http


# class ClientsIncidents(http.Controller):
#     @http.route('/clients_incidents/clients_incidents', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/clients_incidents/clients_incidents/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('clients_incidents.listing', {
#             'root': '/clients_incidents/clients_incidents',
#             'objects': http.request.env['clients_incidents.clients_incidents'].search([]),
#         })

#     @http.route('/clients_incidents/clients_incidents/objects/<model("clients_incidents.clients_incidents"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('clients_incidents.object', {
#             'object': obj
#         })

