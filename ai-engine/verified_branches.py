"""Narrow source-derived explanations, never execute repository code.

Only complete Python modules with literal environment defaults and simple
straight-line branch shapes qualify. Unknown bindings/shapes return no answer.
"""
import ast
import re


def required_claims(query, evidence):
    """Return only a literal decode option; never infer runtime enforcement from config."""
    if not re.search(r'\bclaims?\b',query,re.I) or not re.search(r'\brequir\w*\b',query,re.I): return None
    found=[]
    for index,excerpt in enumerate(evidence,1):
        body=excerpt.split('\n',2)[-1]
        if '... omitted source lines ...' in body: continue
        source=re.sub(r'(?m)^\d+: ','',body)
        try: tree=ast.parse(source)
        except (SyntaxError,ValueError,RecursionError): continue
        for node in ast.walk(tree):
            if not isinstance(node,ast.Call) or ast.unparse(node.func)!='jwt.decode': continue
            options=next((item.value for item in node.keywords if item.arg=='options'),None)
            if not isinstance(options,ast.Dict): continue
            values=[value for key,value in zip(options.keys,options.values) if isinstance(key,ast.Constant) and key.value=='require']
            if len(values)!=1 or not isinstance(values[0],(ast.List,ast.Tuple)): continue
            names=values[0].elts
            if not names or not all(isinstance(name,ast.Constant) and isinstance(name.value,str) and re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]{0,60}',name.value) for name in names): continue
            quote=ast.get_source_segment(source,node)
            if quote and 12<=len(quote)<=2000:
                found.append((index,quote,[name.value for name in names]))
    if len(found)!=1:return None
    index,quote,names=found[0]
    return {'source':index,'quote':quote,'text':'The `jwt.decode` options explicitly require the claim names '+', '.join(f'`{name}`' for name in names)+'.'}


def explain_branch(query, evidence):
    query=query.replace('`','')
    if len(set(re.findall(r'\b[A-Z][A-Z0-9_]{3,}\b',query)))>1: return None
    if re.search(r'\b(?:compare|versus|unless|instead|rather)\b|\bnot\s+(?:unset|shorter|fewer)\b',query,re.I): return None
    for index, excerpt in enumerate(evidence, 1):
        header, _, body = excerpt.partition('\n')
        if not re.match(r'Source: .*\.py:1-\d+$', header): continue
        body = body.split('\n', 1)[-1]
        rows = [re.match(r'^(\d+): (.*)$', line) for line in body.splitlines()]
        if not rows or not all(rows) or [int(row[1]) for row in rows] != list(range(1,len(rows)+1)): continue
        source = '\n'.join(row[2] for row in rows)
        try: tree = ast.parse(source)
        except (SyntaxError, ValueError, RecursionError): continue
        # No arbitrary top-level execution or rebinding of imported/builtin names.
        if any(not isinstance(node,(ast.Import,ast.ImportFrom,ast.FunctionDef)) for node in tree.body): continue
        if not any(isinstance(node,ast.Import) and any(a.name=='os' and a.asname is None for a in node.names) for node in tree.body): continue
        functions = {node.name:node for node in tree.body if isinstance(node,ast.FunctionDef)}
        if len(functions) != sum(isinstance(node,ast.FunctionDef) for node in tree.body): continue
        protected={'os','ValueError','RuntimeError','len'}
        bindings={node.name for node in functions.values()}
        for node in tree.body:
            if isinstance(node,(ast.Import,ast.ImportFrom)):
                for alias in node.names:
                    if isinstance(node,ast.Import) and alias.name=='os' and alias.asname is None: continue
                    bindings.add(alias.asname or alias.name.split('.')[0])
        if protected & bindings: continue
        for function in functions.values():
            if function.decorator_list or any(arg.arg in protected for arg in ast.walk(function.args) if isinstance(arg,ast.arg)): continue
            statements = list(function.body)
            if statements and isinstance(statements[0],ast.Expr) and isinstance(statements[0].value,ast.Constant) and isinstance(statements[0].value.value,str): statements.pop(0)
            if len(statements)<2 or not isinstance(statements[0],ast.Assign) or len(statements[0].targets)!=1 or not isinstance(statements[0].targets[0],ast.Name): continue
            variable = statements[0].targets[0].id; call=statements[0].value
            if variable in protected: continue
            if not isinstance(call,ast.Call) or ast.unparse(call.func)!='os.environ.get' or len(call.args)!=2 or call.keywords: continue
            name,default=call.args
            if not isinstance(name,ast.Constant) or not isinstance(name.value,str) or name.value not in query or not isinstance(default,ast.Constant) or default.value!='': continue
            if sum(isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store) and n.id==variable for n in ast.walk(function))!=1: continue
            guard=statements[1]
            if not isinstance(guard,ast.If) or guard.orelse: continue
            text=None
            if (len(statements)==3 and isinstance(guard.test,ast.BoolOp) and isinstance(guard.test.op,ast.And)
                and isinstance(guard.test.values[0],ast.Name) and guard.test.values[0].id==variable
                and re.search(r'\b(?:when|if|with)\s+'+re.escape(name.value)+r'\s+(?:is\s+)?unset\b',query,re.I)
                and len(guard.body)==1 and isinstance(guard.body[0],ast.Return) and isinstance(statements[2],ast.Raise)):
                named={name for name in functions if re.search(r'\b'+re.escape(name)+r'\b',query)}
                if named and named!={function.name}: continue
                parameters={part for arg in ast.walk(function.args) if isinstance(arg,ast.arg) for part in arg.arg.split('_') if len(part)>=4}
                if not named and not parameters & set(re.findall(r'\b\w+\b',query.lower())): continue
                raised=statements[2].exc
                if not isinstance(raised,ast.Call) or not isinstance(raised.func,ast.Name) or raised.func.id not in ('ValueError','RuntimeError') or len(raised.args)!=1 or not isinstance(raised.args[0],ast.Constant) or not isinstance(raised.args[0].value,str): continue
                skipped=', '.join('`'+ast.unparse(part)+'`' for part in guard.test.values[1:])
                text=(f'With `{name.value}` unset, `{variable}` is the empty string and the first operand is falsy. '
                      f'Python short-circuiting skips {skipped}. The guarded body '
                      f'(`{ast.unparse(guard.body[0])}`) is also skipped. '
                      f'Execution then raises `{ast.unparse(raised)}`; the function cannot return from the skipped body.')
            test=guard.test
            if (text is None and len(statements)==3 and isinstance(statements[2],ast.Return)
                and isinstance(statements[2].value,ast.Name) and statements[2].value.id==variable
                and isinstance(test,ast.Compare) and len(test.ops)==1 and isinstance(test.ops[0],ast.Lt)
                and isinstance(test.left,ast.Call) and ast.unparse(test.left)==f'len({variable})'
                and len(test.comparators)==1 and isinstance(test.comparators[0],ast.Constant)
                and type(test.comparators[0].value) is int and len(guard.body)==1 and isinstance(guard.body[0],ast.Raise)):
                threshold=test.comparators[0].value
                if not re.search(re.escape(name.value)+r'\s+(?:(?:is|has)\s+)?(?:shorter than|fewer than)\s+'+str(threshold)+r'\b',query,re.I): continue
                raised=guard.body[0].exc
                if not isinstance(raised,ast.Call) or not isinstance(raised.func,ast.Name) or raised.func.id not in ('ValueError','RuntimeError') or len(raised.args)!=1 or not isinstance(raised.args[0],ast.Constant) or not isinstance(raised.args[0].value,str): continue
                callers=[candidate for candidate in functions.values() if re.search(r'\b'+re.escape(candidate.name)+r'\b',query) and not candidate.decorator_list
                         and any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id==function.name
                                 for n in ast.walk(candidate))]
                if len(callers)!=1: continue
                caller=callers[0]
                if function.args.args or function.args.posonlyargs or function.args.kwonlyargs or function.args.vararg or function.args.kwarg: continue
                if any(isinstance(n,ast.arg) and n.arg==function.name or isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store) and n.id==function.name for n in ast.walk(caller)): continue
                if any(isinstance(n,(ast.Try,ast.If,ast.With,ast.For,ast.While,ast.Lambda,ast.FunctionDef)) for stmt in caller.body for n in ast.walk(stmt)): continue
                returns=[n for n in caller.body if isinstance(n,ast.Return) and isinstance(n.value,ast.Call)
                         and any(isinstance(a,ast.Call) and isinstance(a.func,ast.Name) and a.func.id==function.name for a in n.value.args)]
                if len(returns)!=1 or caller.body[-1] is not returns[0]: continue
                if any(isinstance(a,ast.Call) and isinstance(a.func,ast.Name) and a.func.id==function.name
                       and (a.args or a.keywords) for a in returns[0].value.args): continue
                if any(isinstance(n,ast.Call) and ast.unparse(n.func) not in ('datetime.now','timedelta') for stmt in caller.body[:-1] for n in ast.walk(stmt)): continue
                text=(f'With `{name.value}` shorter than {threshold} characters, `{function.name}()` raises '
                      f'`{ast.unparse(raised)}`. In `{caller.name}`, this helper is evaluated as an argument '
                      f'before `{ast.unparse(returns[0].value.func)}()` can run. The exception propagates '
                      f'and no token/value is returned through that call.')
                first=min(function.lineno,caller.lineno); last=max(function.end_lineno,caller.end_lineno)
                quote='\n'.join(source.splitlines()[first-1:last])
                if len(quote)<=2000: return {'addressed':True,'claims':[{'text':text,'source':index,'quote':quote}]}
            quote=ast.get_source_segment(source,function)
            if text and quote and len(quote)<=2000:
                return {'addressed':True,'claims':[{'text':text,'source':index,'quote':quote}]}
    return None
