odoo.define("autoinfo_sign_oca.systray_patch", function (require) {
    "use strict";

    var RequestMenu = require("sign_oca.systray");
    var session = require("web.session");

    RequestMenu.include({
        _onSignOcaRequestFilterClick: function (event) {
            var data = _.extend(
                {},
                $(event.currentTarget).data(),
                $(event.target).data()
            );
            var partnerRootId = data.partner_root_id || session.partner_id;
            var domain = [
                ["request_id.state", "=", "sent"],
                ["partner_id", "child_of", [partnerRootId]],
                ["signed_on", "=", false],
            ];
            if (data.res_model) {
                domain.push(["model", "=", data.res_model]);
            }
            this.do_action({
                type: "ir.actions.act_window",
                name: data.model_name,
                res_model: "sign.oca.request.signer",
                views: [
                    [false, "list"],
                    [false, "kanban"],
                    [false, "form"],
                ],
                search_view_id: [false],
                domain: domain,
            });
        },
    });
});
