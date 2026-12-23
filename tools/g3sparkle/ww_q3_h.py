"""helpers for the ww_q3 specs"""
def M(who, act, say, find=None, text=None):
    d = dict(who=who, act=act, say=say)
    if find is not None: d['find'] = find
    if text is not None: d['text'] = text
    return d
def ASK(q, *pairs): return dict(who='clara', q=q, opts=[dict(t=t, reply=r) for t, r in pairs])
def G(q, *opts): return dict(q=q, opts=[dict(t=t, ok=ok, why=w) for t, ok, w in opts])

