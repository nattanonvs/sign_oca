from odoo import fields, models


class SignOcaTemplate(models.Model):
    _inherit = "sign.oca.template"

    model = fields.Char(
        string="Model (Technical)",
        compute="_compute_model",
        compute_sudo=True,
        store=True,
    )


class SignOcaRequest(models.Model):
    _inherit = "sign.oca.request"

    signer_ids = fields.One2many(
        "sign.oca.request.signer",
        inverse_name="request_id",
        string="Signers",
        auto_join=True,
        copy=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
    )

    signer_id = fields.Many2one(
        comodel_name="sign.oca.request.signer",
        string="Signer (Current)",
        compute="_compute_signer_id",
        store=True,
        help="The signer related to the active user.",
    )
