from odoo import SUPERUSER_ID, api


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
    env.cr.commit()
