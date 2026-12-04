import unittest
from pathlib import Path
from verified_branches import explain_branch, required_claims
from answers import validate_grounded


class BranchTests(unittest.TestCase):
    def test_required_claim_list_is_a_literal_source_fact_not_an_enforcement_inference(self):
        source='jwt.decode(token, key, options={"require": ["exp", "sub"]})'
        claim=required_claims('Give required claim names',self.evidence(source))
        self.assertIn('`exp`, `sub`',claim['text'])
        validate_grounded({'addressed':True,'claims':[claim]},self.evidence(source))
        self.assertIsNone(required_claims('Give required claim names',self.evidence(source.replace('["exp", "sub"]','configured_names'))))
        self.assertIsNone(required_claims('Give required claim names',self.evidence(source+'\n'+source)))

    def evidence(self,source):
        lines=source.splitlines()
        return [f'Source: auth.py:1-{len(lines)}\nEntity: auth\n'+'\n'.join(f'{i}: {line}' for i,line in enumerate(lines,1))]

    def setUp(self):
        self.source=(Path(__file__).parents[1]/'sample_code/auth_service.py').read_text()
        self.guard='Can any password succeed when ARGUS_DEMO_ADMIN_HASH is unset? Explain skipped checks.'
        self.secret='What happens when generate_token uses ARGUS_DEMO_JWT_SECRET shorter than 32 characters?'

    def test_sample_branches_explain_all_requested_steps_and_pass_original_quote_validator(self):
        for question in (self.guard,self.secret):
            result=explain_branch(question,self.evidence(self.source))
            self.assertIsNotNone(result)
            answer,_=validate_grounded(result,self.evidence(self.source))
            if question==self.guard:
                for part in ('username','hmac.compare_digest','generate_token','Unauthorized','empty string'):
                    self.assertIn(part,answer)
            else:
                for part in ('RuntimeError','before','jwt.encode','exception','32'):
                    self.assertIn(part.lower(),answer.lower())

    def test_unsupported_conditions_and_rebound_names_do_not_take_static_route(self):
        variants=[self.source.replace('import os','import os\nos = other'),
                  self.source.replace('expected and username','expected or username'),
                  self.source.replace('"ARGUS_DEMO_ADMIN_HASH", ""','"ARGUS_DEMO_ADMIN_HASH", "ready"'),
                  self.source.replace('def login_user(', '@decorator\ndef login_user('),
                  self.source+'\ndef ValueError(message):\n    return message\n']
        for source in variants:
            with self.subTest(source=source[-80:]):
                self.assertIsNone(explain_branch(self.guard,self.evidence(source)))
        self.assertIsNone(explain_branch(self.guard.replace('unset','set'),self.evidence(self.source)))
        self.assertIsNone(explain_branch(self.secret.replace('32','64'),self.evidence(self.source)))

    def test_gaps_partial_evidence_and_helper_shadowing_refuse_static_analysis(self):
        evidence=self.evidence(self.source)
        self.assertIsNone(explain_branch(self.guard,[evidence[0].replace('33:','... omitted ...\n33:')]))
        self.assertIsNone(explain_branch(self.secret,self.evidence(self.source.replace('def generate_token(user_id: str)','def generate_token(user_id: str, _secret)'))))
        self.assertIsNone(explain_branch(self.secret,self.evidence(self.source.replace('jwt.encode(payload, _secret()', 'jwt.encode(payload, _secret(123)'))))
