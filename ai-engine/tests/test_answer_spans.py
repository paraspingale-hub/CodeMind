"""Source support IDs must never select invented, omitted or mismatched text."""
import unittest
from answer_spans import support_catalog, resolve_support, response_schema, complete_sources
from answers import validate_grounded


class SupportTests(unittest.TestCase):
    def test_branch_contract_requires_condition_skipped_checks_and_outcome(self):
        catalog={'1:1-2':{'source':1,'quote':'if enabled:\n    return True'}}
        schema=response_schema(catalog,branch=True)
        self.assertEqual(schema['required'],['addressed','condition','skipped','outcome'])
        review={'addressed':True,**{key:{'text':key,'support':'1:1-2'} for key in ('condition','skipped','outcome')}}
        resolved=resolve_support(review,catalog)
        self.assertEqual([claim['text'] for claim in resolved['claims']],['condition','skipped','outcome'])

    def test_support_resolves_to_original_contiguous_source_and_old_validator(self):
        evidence=['Source: a.py:1-4\nEntity: f\n1: def f(enabled):\n2:     if enabled:\n3:         return True\n4:     return False']
        catalog=support_catalog(evidence)
        review=resolve_support({'addressed':True,'claims':[{'text':'False returns False.', 'support':'1:1-4'}]},catalog)
        answer,claims=validate_grounded(review,evidence)
        self.assertEqual(answer,'False returns False.')
        self.assertIn('return False',claims[0]['quote'])
        self.assertNotIn('1:',claims[0]['quote'])

    def test_omitted_lines_cannot_be_bridged(self):
        evidence=['Source: a.py:1-8\nEntity: f\n1: def f():\n2:     before()\n... omitted source lines ...\n7:     after()\n8:     return False']
        catalog=support_catalog(evidence)
        self.assertNotIn('1:1-8',catalog)
        self.assertTrue(catalog)
        self.assertFalse(complete_sources(evidence,catalog))
        self.assertTrue(all('omitted' not in item['quote'] for item in catalog.values()))

    def test_wrong_source_unknown_id_and_invalid_shapes_are_rejected(self):
        catalog=support_catalog(['Source: a.py:1-1\nEntity: f\n1: return denied'])
        for claim in ({'support':'2:1-1'}, {'support':'1:1-100'}, {'support':True}, None):
            with self.subTest(claim=claim), self.assertRaises(ValueError):
                resolve_support({'addressed':True,'claims':[claim]},catalog)

    def test_catalog_bounds_quotes_and_schema_preserves_refusal(self):
        evidence=['Source: a.py:1-100\nEntity: f\n'+'\n'.join(f'{i}: '+('x'*180) for i in range(1,101))]
        catalog=support_catalog(evidence)
        self.assertTrue(all(len(item['quote'])<=2000 for item in catalog.values()))
        self.assertFalse(complete_sources(evidence,catalog))
        self.assertEqual(resolve_support({'addressed':False,'claims':[]},catalog),{'addressed':False,'claims':[]})
        self.assertEqual(response_schema(catalog)['properties']['claims']['maxItems'],4)

    def test_literal_colons_and_source_numbers_are_preserved(self):
        evidence=['Source: a.py:12-13\nEntity: f\n12: text = "12: a  b"\n13: return text']
        catalog=support_catalog(evidence)
        self.assertEqual(catalog['1:12-13']['quote'],'text = "12: a  b"\nreturn text')
