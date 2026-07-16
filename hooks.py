from odoo import SUPERUSER_ID, api


def sync_requested_list_menu(env):
    request_menu = env.ref("sign_oca.sign_oca_request_menu", raise_if_not_found=False)
    autoinfo_menu = env.ref(
        "autoinfo_sign_oca.autoinfo_sign_oca_request_signer_menu",
        raise_if_not_found=False,
    )
    portable_action = env.ref(
        "autoinfo_sign_oca.autoinfo_sign_oca_request_signer_portable_action",
        raise_if_not_found=False,
    )
    if not request_menu or not autoinfo_menu or not portable_action:
        return

    autoinfo_menu.write(
        {
            "name": "Requested List",
            "parent_id": request_menu.id,
            "action": "ir.actions.act_window,%s" % portable_action.id,
            "active": True,
        }
    )

    duplicate_menus = env["ir.ui.menu"]
    for menu in request_menu.child_id:
        if menu.id == autoinfo_menu.id or not menu.action:
            continue
        if menu.action._name != "ir.actions.act_window":
            continue
        if menu.action.res_model != "sign.oca.request.signer":
            continue
        if (menu.name or "").strip() not in ("Requested List", "Requested List Legacy"):
            continue
        if menu.action == portable_action:
            continue
        if menu.action == env.ref(
            "sign_oca.sign_oca_request_signer_act_window",
            raise_if_not_found=False,
        ):
            duplicate_menus |= menu
    if duplicate_menus:
        duplicate_menus.write({"active": False})


def post_init_hook(cr, registry):
    env = api.Environment(cr, SUPERUSER_ID, {})
    cr.execute(
        """
        UPDATE sign_oca_request_signer s
        SET model = COALESCE(
            NULLIF(split_part(r.record_ref, ',', 1), ''),
            t.model,
            'sign.oca.request'
        )
        FROM sign_oca_request r
        LEFT JOIN sign_oca_template t ON r.template_id = t.id
        WHERE s.request_id = r.id
          AND (s.model IS NULL OR s.model = '')
        """
    )
    cr.execute(
        """
        UPDATE sign_oca_request_signer s
        SET res_id = CASE
            WHEN r.record_ref IS NOT NULL
             AND r.record_ref != ''
             AND position(',' in r.record_ref) > 0
            THEN NULLIF(split_part(r.record_ref, ',', 2), '')::int
            ELSE NULL
        END
        FROM sign_oca_request r
        WHERE s.request_id = r.id
          AND (s.res_id IS NULL OR s.res_id = 0)
          AND r.record_ref IS NOT NULL
          AND r.record_ref != ''
        """
    )
    sync_requested_list_menu(env)
    env.cr.commit()
