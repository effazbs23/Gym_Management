
from odoo import fields, models

class GymMember(models.Model):
    _name = 'gym.member'
    _description = 'Gym Member Model'

    name = fields.Char(required=True)
    email = fields.Char()
    phone = fields.Char(required=True)
    join_date = fields.Date(required=True)

    status = fields.Selection(
        selection=[
            ('new', 'New'),
            ('expired','Expired'),
            ('cancelled','Cancelled'),
            ('active','Active')
        ]
    )
    