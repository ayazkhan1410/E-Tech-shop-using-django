from django.test import TestCase

from .models import Cart, CustomUser, Product


class CartTests(TestCase):
    fixtures = ["catalog"]

    def test_adding_a_product_twice_raises_its_quantity(self):
        user = CustomUser.objects.create_user(email="shopper@example.com", password="Sample-pass-42")
        self.client.force_login(user)
        product = Product.objects.first()

        for _ in range(2):
            response = self.client.get(f"/checkout_cart/{product.slug}", headers={"Referer": "/"})
            self.assertEqual(response.status_code, 302)

        item = Cart.objects.get(user=user, product=product)
        self.assertEqual(item.quantity, 2)
        self.assertContains(self.client.get("/add_to_cart"), product.product_name)
