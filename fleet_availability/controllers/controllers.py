# from odoo import http


# class FleetAvailability(http.Controller):
#     @http.route('/fleet_availability/fleet_availability', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/fleet_availability/fleet_availability/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('fleet_availability.listing', {
#             'root': '/fleet_availability/fleet_availability',
#             'objects': http.request.env['fleet_availability.fleet_availability'].search([]),
#         })

#     @http.route('/fleet_availability/fleet_availability/objects/<model("fleet_availability.fleet_availability"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('fleet_availability.object', {
#             'object': obj
#         })

