# from odoo import http


# class ClientsDocuments(http.Controller):
#     @http.route('/clients_documents/clients_documents', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/clients_documents/clients_documents/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('clients_documents.listing', {
#             'root': '/clients_documents/clients_documents',
#             'objects': http.request.env['clients_documents.clients_documents'].search([]),
#         })

#     @http.route('/clients_documents/clients_documents/objects/<model("clients_documents.clients_documents"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('clients_documents.object', {
#             'object': obj
#         })

