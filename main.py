"""Best One Line of Python — flatten any nested list with a self-applying lambda.

The one-liner below is a genuine tool, not a party trick: it flattens a
deeply nested list or tuple of any depth without `def`, without a named function and
without recursion machinery — the lambda passes itself to itself as its
first argument, so it can call itself. Drop the inner lambda into real code
whenever a nested structure needs flattening.
"""

import os

ONE_LINER = "print((lambda f:f(f,[[1,[2,[3,[4,[5]]]]],6,[7,[8,[9,[10]]]],(11,12)]))(lambda s,x:[y for i in x for y in s(s,i)] if isinstance(x,(list,tuple)) else [x]))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ONE_LINER)
