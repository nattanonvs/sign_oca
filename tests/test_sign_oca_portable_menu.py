from odoo.addons.autoinfo_sign_oca.hooks import sync_requested_list_menu
from odoo.tests.common import TransactionCase, tagged


@tagged("-at_install", "post_install")
class TestSignOcaPortableMenu(TransactionCase):
    def test_portable_action_defaults(self):
        action = self.env.ref(
            "autoinfo_sign_oca.autoinfo_sign_oca_request_signer_portable_action"
        )

        self.assertEqual(action.res_model, "sign.oca.request.signer")
        self.assertEqual(action.name, "Requested List")
        self.assertEqual(action.view_mode, "tree,kanban,form")
        self.assertEqual(
            action.search_view_id,
            self.env.ref(
                "autoinfo_sign_oca.autoinfo_sign_oca_request_signer_search_view"
            ),
        )
        self.assertEqual(
            action.context,
            "{'search_default_group_by_request_id': 1}",
        )
        tree_action_view = self.env.ref(
            "autoinfo_sign_oca.autoinfo_sign_oca_request_signer_tree_action_view"
        )
        tree_view = self.env.ref(
            "autoinfo_sign_oca.autoinfo_sign_oca_request_signer_tree_view"
        )
        self.assertEqual(tree_action_view.act_window_id, action)
        self.assertEqual(tree_action_view.view_id, tree_view)
        self.assertIn('name="create_date"', tree_view.arch_db)
        self.assertIn('string="Create On"', tree_view.arch_db)

    def test_portable_menu_points_to_portable_action(self):
        menu = self.env.ref("autoinfo_sign_oca.autoinfo_sign_oca_request_signer_menu")
        action = self.env.ref(
            "autoinfo_sign_oca.autoinfo_sign_oca_request_signer_portable_action"
        )

        self.assertEqual(menu.name, "Requested List")
        self.assertEqual(menu.parent_id, self.env.ref("sign_oca.sign_oca_request_menu"))
        self.assertEqual(menu.action, action)

    def test_sync_requested_list_menu_hides_duplicate_signer_menu(self):
        request_menu = self.env.ref("sign_oca.sign_oca_request_menu")
        legacy_menu = self.env["ir.ui.menu"].create(
            {
                "name": "Requested List Legacy",
                "parent_id": request_menu.id,
                "action": "ir.actions.act_window,%s"
                % self.env.ref("sign_oca.sign_oca_request_signer_act_window").id,
                "sequence": 34,
            }
        )

        sync_requested_list_menu(self.env)
        legacy_menu.invalidate_cache()

        self.assertFalse(legacy_menu.active)

    def test_sync_requested_list_menu_keeps_other_signer_menu(self):
        request_menu = self.env.ref("sign_oca.sign_oca_request_menu")
        other_menu = self.env["ir.ui.menu"].create(
            {
                "name": "Signer Archive",
                "parent_id": request_menu.id,
                "action": "ir.actions.act_window,%s"
                % self.env.ref("sign_oca.sign_oca_request_signer_act_window").id,
                "sequence": 36,
            }
        )

        sync_requested_list_menu(self.env)
        other_menu.invalidate_cache()

        self.assertTrue(other_menu.active)
