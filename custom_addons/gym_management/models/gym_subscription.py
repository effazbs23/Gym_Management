
from odoo import fields, models

class GymSubscription(models.Model):
    _name = 'gym.subscription'
    _description = 'Gym Subscription Model'

    start_date = fields.Date(required=True)
    end_date = fields.Date(required=True)


