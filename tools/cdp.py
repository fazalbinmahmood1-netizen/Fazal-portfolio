# Headless Chromium over --remote-debugging-pipe, stdlib only
import subprocess,os,json,base64,tempfile,glob,time
EXE=[p for p in glob.glob(os.path.expanduser('~/Library/Caches/ms-playwright/chromium_headless_shell-1259/*/*')) if os.access(p,os.X_OK) and os.path.isfile(p) and 'headless' in os.path.basename(p)][0]
class Chrome:
    def __init__(s):
        r1,s.w=os.pipe(); s.r,w2=os.pipe()
        def pre():
            a=os.dup(r1);b=os.dup(w2);os.dup2(a,3);os.dup2(b,4)
        s.tmp=tempfile.mkdtemp()
        s.p=subprocess.Popen([EXE,'--remote-debugging-pipe','--hide-scrollbars','--no-first-run','--user-data-dir='+s.tmp],preexec_fn=pre,close_fds=False,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        os.close(r1);os.close(w2);s.buf=b'';s.n=0;s.ev=[]
    def _read(s):
        while b'\0' not in s.buf:
            d=os.read(s.r,1<<20)
            if not d: raise RuntimeError('browser closed')
            s.buf+=d
        m,s.buf=s.buf.split(b'\0',1);return json.loads(m)
    def send(s,method,sid=None,**params):
        s.n+=1;i=s.n;m={'id':i,'method':method,'params':params}
        if sid:m['sessionId']=sid
        os.write(s.w,json.dumps(m).encode()+b'\0')
        while True:
            r=s._read()
            if r.get('id')==i:
                if 'error' in r: raise RuntimeError(r['error'])
                return r['result']
            s.ev.append(r)
    def page(s,w,h,mobile):
        t=s.send('Target.createTarget',url='about:blank')['targetId']
        sid=s.send('Target.attachToTarget',targetId=t,flatten=True)['sessionId']
        s.send('Page.enable',sid)
        s.send('Emulation.setDeviceMetricsOverride',sid,width=w,height=h,deviceScaleFactor=1,mobile=mobile)
        if mobile: s.send('Emulation.setTouchEmulationEnabled',sid,enabled=True)
        return sid
    def goto(s,sid,url):
        s.ev=[];s.send('Page.navigate',sid,url=url)
        while not any(e.get('method')=='Page.loadEventFired' and e.get('sessionId')==sid for e in s.ev): s.ev.append(s._read())
        s.js(sid,"""(async()=>{await document.fonts.ready;document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');
        const H=document.documentElement.scrollHeight;for(let y=0;y<H;y+=innerHeight*.7){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}
        await Promise.race([Promise.all([...document.images].map(i=>i.complete||new Promise(r=>{i.onload=i.onerror=r}))),new Promise(r=>setTimeout(r,8000))]);scrollTo(0,0);await new Promise(r=>setTimeout(r,250))})()""")
    def js(s,sid,e):
        r=s.send('Runtime.evaluate',sid,expression=e,awaitPromise=True,returnByValue=True)
        if 'exceptionDetails' in r: raise RuntimeError(str(r['exceptionDetails'])[:600])
        return r['result'].get('value')
    def shot(s,sid,path,y=0,h=None,w=None,scale=1):
        full=s.js(sid,'document.documentElement.scrollHeight');W=w or s.js(sid,'innerWidth')
        h=min(h or full,full-y)
        d=s.send('Page.captureScreenshot',sid,format='png',captureBeyondViewport=True,clip=dict(x=0,y=y,width=W,height=h,scale=scale))
        open(path,'wb').write(base64.b64decode(d['data']))
    def close(s):
        try:s.send('Browser.close')
        except Exception:pass
        s.p.wait(timeout=10)
