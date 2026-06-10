from odoo import _, api, models, modules


class ResUsers(models.Model):
    _inherit = "res.users"

    @api.model
    def sign_oca_request_user_count(self):
        requests = {}
        partner_root_id = self.env.user.partner_id.commercial_partner_id.id
        domain = [
            ("request_id.state", "=", "sent"),
            ("signed_on", "=", False),
            ("partner_id", "child_of", [partner_root_id]),
        ]
        signer_model = self.env["sign.oca.request.signer"]
        signer_groups = signer_model.read_group(domain, ["model"], ["model"])
        for signer_group in signer_groups:
            signers = signer_model.search(signer_group.get("__domain"))
            if not signers:
                continue

            models_signers = {}
            if signer_group["model"]:
                models_signers[signer_group["model"]] = signers
            else:
                for signer in signers:
                    model = signer.model or signer.request_id.template_id.model or "sign.oca.request"
                    models_signers.setdefault(model, self.env["sign.oca.request.signer"])
                    models_signers[model] |= signer

            for model, model_signers in models_signers.items():
                total_records = len(model_signers.mapped("request_id"))
                Model = self.env.get(model)
                if Model:
                    record = self.env[model]
                    requests[model] = {
                        "name": record._description,
                        "model": model,
                        "icon": modules.module.get_module_icon(
                            record._original_module or "sign_oca"
                        ),
                        "total_records": total_records,
                        "partner_root_id": partner_root_id,
                    }
                else:
                    requests[model] = {
                        "name": _("Sign Requests"),
                        "model": False,
                        "icon": modules.module.get_module_icon("sign_oca"),
                        "total_records": total_records,
                        "partner_root_id": partner_root_id,
                    }
        return list(requests.values())
