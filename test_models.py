import logging
import unittest
from tests.factories import ProductFactory  
from service.models import Product          

class TestProductModel(unittest.TestCase):
  

    def test_find_by_name(self):
        
        products = ProductFactory.create_batch(5)
        for product in products:
            product.create()

     
        name = products[0].name

        expected_count = len([p for p in products if p.name == name])

        found = Product.find_by_name(name)

   
        found_list = list(found)

 
        self.assertEqual(len(found_list), expected_count)

       
        for product in found_list:
            self.assertEqual(product.name, name)
            logging.debug(f"Found product: {product.name} (ID: {product.id})")
