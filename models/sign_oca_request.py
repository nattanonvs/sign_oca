from odoo import models


class SignOcaRequest(models.Model):
    _inherit = "sign.oca.request"

    def action_send(self, sign_now=False, message=""):
        result = super().action_send(sign_now=sign_now, message=message)
        for record in self:
            record.message_subscribe(partner_ids=record.signer_ids.partner_id.ids)
            self.env["bus.bus"]._sendone(
                (self._cr.dbname, "sign.oca"),
                "sign_oca/updated",
                {"request_id": record.id},
            )
        return result


class SignOcaRequestSigner(models.Model):
    _inherit = "sign.oca.request.signer"

    def _register_hook(self):
        result = super()._register_hook()
        from odoo.addons.autoinfo_sign_oca.hooks import sync_requested_list_menu

        sync_requested_list_menu(self.env)
        return result

    def action_preview_safe(self):
        self.ensure_one()
        access_token = self.sudo()._portal_ensure_token()
        return {
            "type": "ir.actions.act_url",
            "target": "new",
            "url": "/sign_oca/document/%s/%s" % (self.id, access_token),
        }

    def action_sign(self, items, access_token=False):
        result = super().action_sign(items, access_token=access_token)
        for signer in self:
            self.env["bus.bus"]._sendone(
                (self._cr.dbname, "sign.oca"),
                "sign_oca/updated",
                {"request_id": signer.request_id.id},
            )
        return result
