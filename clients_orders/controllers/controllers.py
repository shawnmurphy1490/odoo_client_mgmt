# from odoo import http


# class ClientsOrders(http.Controller):
#     @http.route('/clients_orders/clients_orders', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/clients_orders/clients_orders/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('clients_orders.listing', {
#             'root': '/clients_orders/clients_orders',
#             'objects': http.request.env['clients_orders.clients_orders'].search([]),
#         })

#     @http.route('/clients_orders/clients_orders/objects/<model("clients_orders.clients_orders"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('clients_orders.object', {
#             'object': obj
#         })

