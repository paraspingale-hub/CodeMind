"""Bound model support choices to contiguous excerpts already supplied as evidence.

This removes code copying from decoding, not source validation or semantic review.
The caller still validates resolved quotes and freshly rechecks source hashes.
"""
import ast
import re


def support_catalog(evidence):
    catalog = {}
    for source, excerpt in enumerate(evidence, 1):
        body = excerpt.split('\n', 2)[-1]
        groups, group = [], []
        for line in body.splitlines():
            match = re.match(r'^(\d+): (.*)$', line)
            if not match:
                if group: groups.append(group); group = []
                continue
            number, text = int(match[1]), match[2]
            if group and number != group[-1][0] + 1:
                groups.append(group); group = []
            group.append((number, text))
        if group: groups.append(group)
        for group in groups:
            def add(start, end):
                selected = group[start:end]
                if not selected: return
                quote = '\n'.join(text for _, text in selected)
                if 12 <= len(quote.strip()) <= 2000:
                    key = f'{source}:{selected[0][0]}-{selected[-1][0]}'
                    catalog[key] = {'source': source, 'quote': quote}
            add(0, len(group))
            try:
                tree = ast.parse('\n'.join(text for _, text in group))
                for node in ast.walk(tree):
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.If, ast.Try)):
                        add(node.lineno - 1, node.end_lineno)
            except (SyntaxError, ValueError, RecursionError):
                pass
            for start in range(0, len(group), 8):
                add(start, min(start + 16, len(group)))
    return dict(list(catalog.items())[:128])


def response_schema(catalog, branch=False):
    schema = {'type': 'object', 'additionalProperties': False,
        'required': ['addressed', 'claims'], 'properties': {
            'addressed': {'type': 'boolean'}, 'claims': {'type': 'array', 'maxItems': 4,
                'items': {'type': 'object', 'additionalProperties': False,
                    'required': ['text', 'support'], 'properties': {
                        'text': {'type': 'string', 'minLength': 1, 'maxLength': 1400},
                        'support': {'type': 'string', 'enum': list(catalog)}}}}}}
    if branch:
        claim = schema['properties']['claims']['items']
        schema['required'] = ['addressed', 'condition', 'skipped', 'outcome']
        schema['properties'] = {'addressed': {'type':'boolean'}, **{key:claim for key in ('condition','skipped','outcome')}}
    return schema


def complete_sources(evidence, catalog):
    """Promote only small complete excerpts; keep long/gapped evidence on legacy quotes."""
    for source, excerpt in enumerate(evidence, 1):
        lines = excerpt.split('\n', 2)[-1].splitlines()
        matches = [re.match(r'^(\d+): (.*)$', line) for line in lines]
        if not matches or not all(matches): return False
        numbers = [int(match[1]) for match in matches]
        if numbers != list(range(numbers[0], numbers[-1] + 1)): return False
        if f'{source}:{numbers[0]}-{numbers[-1]}' not in catalog: return False
    return bool(evidence)


def resolve_support(review, catalog):
    if isinstance(review, dict) and all(key in review for key in ('condition','skipped','outcome')):
        review = {'addressed': review.get('addressed'), 'claims':[review[key] for key in ('condition','skipped','outcome')]}
    if not isinstance(review, dict) or not isinstance(review.get('claims'), list):
        raise ValueError('Malformed support response')
    claims = []
    for claim in review['claims']:
        if not isinstance(claim, dict) or not isinstance(claim.get('support'), str) or claim['support'] not in catalog:
            raise ValueError('Unknown support span')
        claims.append({'text': claim.get('text'), **catalog[claim['support']]})
    return {'addressed': review.get('addressed'), 'claims': claims}


INSTRUCTIONS = (
    'Return JSON with addressed (boolean) and claims (one to four objects). '
    'Each claim has text (a complete direct answer) and support (one allowed source:line-line ID below). '
    'Choose a span containing the conditions AND outcome needed for the claim. '
    'The server copies the exact source excerpt; do not copy code or invent IDs. '
    'Cover every part asked: condition, evaluation order, each skipped operand or call, '
    'and final return or exception with message. False A in A and B and C skips B, C and the body; '
    'explain what executes afterward. Argument evaluation raising prevents the outer call. '
    'An except handler catches its listed exception and raises the exception in its body, never the reverse. '
    'Prefer one claim per support span, combining related facts in that claim. '
    'Avoid restating the question or adding introductory sentences. Be concise without omitting requested steps. '
    'Do not repeat facts across claims. If the evidence cannot answer, return addressed:false and claims:[]. '
)

BRANCH_INSTRUCTIONS = (
    'For this branch question use JSON fields addressed, condition, skipped, outcome. '
    'The last three are objects with text and support as specified above (instead of claims). '
    'condition explains the initial condition. skipped must explicitly name each individual skipped '
    'operand/check and call, not just say credential validation is skipped. '
    'outcome must state the final return value or raised exception AND its message. '
    'Do not repeat the condition in skipped or outcome. Set addressed:false if this cannot be established. '
)
