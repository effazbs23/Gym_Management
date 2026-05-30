
from odoo import fields, models

class GymPlan(models.Model):
    _name = 'gym.plan'
    _description = 'Gym Plan Model'

    name = fields.Char(required=True)
    duration = fields.Integer(string="Duration (Days)")
    price = fields.Float(required=True)
    is_active = fields.Boolean(default=True)
