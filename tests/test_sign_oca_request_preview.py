import base64

from odoo.modules.module import get_module_resource
from odoo.tests.common import TransactionCase, tagged


@tagged("-at_install", "post_install")
class TestSignOcaRequestPreview(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.data = base64.b64encode(
            open(
                get_module_resource("sign_oca", "tests", "empty.pdf"),
                "rb",
            ).read()
        )
        cls.partner = cls.env["res.partner"].create({"name": "Preview Signer"})
        cls.request = cls.env["sign.oca.request"].create(
            {
                "data": cls.data,
                "name": "Preview Request",
                "signer_ids": [
                    (
                        0,
                        0,
                        {
                            "partner_id": cls.partner.id,
                            "role_id": cls.env.ref("sign_oca.sign_role_customer").id,
                        },
                    )
                ],
            }
        )
        cls.signer = cls.request.signer_ids

    def test_action_preview_safe_returns_document_url(self):
        self.signer.write({"access_token": False})

        action = self.signer.action_preview_safe()

        self.assertEqual(action["type"], "ir.actions.act_url")
        self.assertEqual(action["target"], "new")
        self.assertEqual(
            action["url"],
            "/sign_oca/document/%s/%s" % (self.signer.id, self.signer.access_token),
        )
        self.assertTrue(self.signer.access_token)
