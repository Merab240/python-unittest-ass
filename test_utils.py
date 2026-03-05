from datetime import datetime
import unittest
from utils import sum_numbers, create_user, filter_adults, find_in_list, parse_json, approximate_division

class TestUtils(unittest.TestCase): 

#-----------1. Exact Equality----
#--assertEqual pass test
    def test_sum_numbers(self):
        sum_results = sum_numbers(2, 3)
        self.assertEqual(sum_results, 5)   

#--assertEqual fail test 
    def test_sum_numbers_fail(self):
       sum_results = sum_numbers(1, 3)
       self.assertEqual(sum_results, 5)

#--assertDictEqual pass test
    def test_create_user(self):
        user = create_user("Merab", 30)
        expected = { "name": "Merab", "age": 30, "created_at": user["created_at"]}
        self.assertDictEqual(user, expected)

#--assertDictEqual fail test
    def test_create_user_fail(self):
        user = create_user("Merab", 30)
        expected = { "name": "Mercy", "age": 20, "created_at": user["created_at"]}
        self.assertDictEqual(user, expected)

#--assertlistEqual pass test
    def test_filter_adults(self):
        users = [{"name": "Cary", "age": 20},{"name": "Bobi", "age": 16},{"name": "Gody", "age": 26}]
        result = filter_adults(users)
        expected = [{"name": "Cary", "age": 20},{"name": "Gody", "age": 26}]
        self.assertListEqual(result, expected)

#--assertlistEqual fail test
    def test_filter_adults_fail(self):
        users = [{"name": "Cary", "age": 20},{"name": "Bobi", "age": 16},{"name": "Gody", "age": 26}]
        result = filter_adults(users)
        expected = [{"name": "Cathy", "age": 20},{"name": "Gody", "age": 26}]
        self.assertListEqual(result, expected)

#--assertEqual pass test
    def test_parse_json(self):
      json_string = '{"name": "Merab", "age": 30}'
      expected = {"name": "Merab", "age": 30}
      data = parse_json(json_string)
      self.assertEqual(data, expected)

#--assertEqual fail test
    def test_parse_json_fail(self):
      json_string = '{"name": "Merab", "age": 30}'
      expected = {"name": "Mercy", "age": 20}
      data = parse_json(json_string)
      self.assertEqual(data, expected)

#----------2. Negative----

#--assertNotEqual pass test
    def test_sum_not_equal(self):
        sum_results = sum_numbers(2, 3)
        self.assertNotEqual(sum_results, 6)

#--assertNotEqual fail test
    def test_sum_not_equal_fail(self):        
        sum_results = sum_numbers(2, 3)
        self.assertNotEqual(sum_results, 5)

#----------3. Trutheness----

#--assertTrue pass test   
    def test_find_in_list(self):
        numbers = [1, 2, 3, 4, 5]
        self.assertTrue(find_in_list(numbers, 5))

#--assertTrue fail test
    def test_find_in_list_fail(self):
        numbers = [1, 2, 3, 4, 5]
        self.assertTrue(find_in_list(numbers, 0))

#-------4. Number Matchers---

#--assertGreater pass test
    def test_approximate_division(self):
        div_result = approximate_division(10, 3)
        self.assertGreater(div_result, 3)

#--assertGreater fail test
    def test_approximate_division_fail(self):
        div_result = approximate_division(10, 3)
        self.assertGreater(div_result, 4)

#---------5. String Matchers---

#assertRegex pass test
    def test_create_user_name(self):
        user = create_user("Allen", 30)
        self.assertRegex(user["name"], r"^[A-Z][a-z]+$")

#assertRegex fail test
    def test_create_user_name_fail(self):
        user = create_user("allen", 30)
        self.assertRegex(user["name"], r"^[A-Z][a-z]+$")


#--------6. Arrays-----

#--assertIn pass test
    def test_find_list_in(self):
        numb = [2, 4, 6, 8, 10]
        self.assertIn(8, numb)
    
#--assertIn fail test
    def test_find_list_in_fail(self):    
        numb = [2, 4, 6, 8, 10]
        self.assertIn(5, numb)

#---------7. Exceptions---



if __name__ == '__main__':
        unittest.main()