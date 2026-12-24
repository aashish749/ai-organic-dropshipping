# call an organic-hub MCP tool over HTTP with the configured token. usage: hubmcp.call(name, args)
import json, os, urllib.request, ssl
_cfg=json.load(open(os.path.expanduser('~/.claude.json')))['mcpServers']['organic-hub']
_ctx=ssl.create_default_context(cafile='/etc/ssl/cert.pem')
def call(name, args):
    body={"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":name,"arguments":args}}
    h={"Content-Type":"application/json","Accept":"application/json, text/event-stream",**_cfg.get('headers',{})}
    r=urllib.request.urlopen(urllib.request.Request(_cfg['url'],data=json.dumps(body).encode(),headers=h),timeout=120,context=_ctx).read().decode()
    if r.lstrip().startswith('event') or 'data:' in r[:20]:
        r=[l[5:] for l in r.splitlines() if l.startswith('data:')][-1]
    res=json.loads(r)['result']; txt=res['content'][0]['text']
    if res.get('isError'): raise RuntimeError(txt)
    return txt
if __name__=='__main__':
    import sys; print(call(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv)>2 else {})[:800])
