# Copyright (C) DEC SARL, Inc - All Rights Reserved.
# Written by Yann Papouin <ypa at decgroupe.com>, Mar 2026

from .common import TestMrpProductionRequestProjectCommon


class TestMrpProductionRequestProject(TestMrpProductionRequestProjectCommon):
    """Test that the project is propagated from sale order to MO via the wizard."""

    def test_01_project_propagated_from_sale_order(self):
        """Test that project_id is copied from sale order to MO."""
        request = self._create_approved_request(qty=1.0, sale_order=self.sale_order)
        self.assertEqual(request.sale_order_id, self.sale_order)
        action = self._create_mo_using_wizard(request, 1.0)
        mo = self.production_model.browse(action["res_id"])
        self.assertTrue(mo)
        self.assertEqual(
            mo.project_id,
            self.project,
            "MO project_id should match the sale order's project_id.",
        )

    def test_02_no_project_without_sale_order(self):
        """Test that project_id is not set on MO when no sale order is linked."""
        request = self._create_approved_request(qty=1.0, sale_order=None)
        self.assertFalse(request.sale_order_id)
        action = self._create_mo_using_wizard(request, 1.0)
        mo = self.production_model.browse(action["res_id"])
        self.assertTrue(mo)
        self.assertFalse(
            mo.project_id,
            "MO project_id should not be set when no sale order is linked.",
        )

    def test_03_no_project_when_sale_order_has_no_project(self):
        """Test MO has no project when the sale order has no project."""
        sale_order_no_project = self.env["sale.order"].create(
            {
                "partner_id": self.env.ref("base.res_partner_1").id,
            }
        )
        self.assertFalse(sale_order_no_project.project_id)
        request = self._create_approved_request(
            qty=1.0, sale_order=sale_order_no_project
        )
        action = self._create_mo_using_wizard(request, 1.0)
        mo = self.production_model.browse(action["res_id"])
        self.assertTrue(mo)
        self.assertFalse(
            mo.project_id,
            "MO project_id should not be set when sale order has no project.",
        )
