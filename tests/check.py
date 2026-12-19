"""Exercise the published static pages with ChromeDriver on GitHub runners."""
import json
import subprocess
import time
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import HTTPError


def call(path, body=None, method=None):
    data = None if body is None else json.dumps(body).encode()
    req = Request("http://127.0.0.1:9515" + path, data,
                  {"Content-Type": "application/json"}, method=method)
    try:
        with urlopen(req, timeout=45) as response:
            return json.load(response)["value"]
    except HTTPError as error:
        raise RuntimeError(error.read().decode()[:1500]) from error


driver = subprocess.Popen(["chromedriver", "--port=9515"])
try:
    for _ in range(50):
        try:
            call("/status")
            break
        except OSError:
            time.sleep(.1)
    session = "/session/" + call("/session", {"capabilities": {"alwaysMatch": {
        "browserName": "chrome", "goog:chromeOptions": {"args": ["--headless", "--disable-gpu"]}
    }}})["sessionId"]
    for width in (320, 390, 768, 1440):
        call(session + "/goog/cdp/execute", {"cmd": "Emulation.setDeviceMetricsOverride",
            "params": {"width": width, "height": 900, "mobile": False, "deviceScaleFactor": 1}})
        for page in ("index.html", "vision.html"):
            print(page, width, flush=True)
            call(session + "/url", {"url": Path("site", page).resolve().as_uri()})
            result = call(session + "/execute/async", {"args": [], "script": """
const done=arguments[0];
(async()=>{
  const q=s=>document.querySelector(s);
  function check(){
    if(document.body.scrollWidth>document.documentElement.clientWidth)
      throw Error('overflow '+document.body.scrollWidth+' / '+document.documentElement.clientWidth);
  }
  check();
  if(q('#roadmap')){
    if(document.querySelectorAll('summary').length!==6) throw Error('roadmap');
    for(const a of document.links) if(a.hash&&!q(a.hash)) throw Error(a.hash);
    for(const s of document.querySelectorAll('summary')){
      s.click(); if(!s.parentElement.open) throw Error(s.innerText); check();
    }
    return;
  }
  for(const img of document.images){
    img.loading='eager';
    await img.decode().catch(()=>{throw Error(img.src)});
  }
  for(const i of [1,1,1,1,0,1]){
    document.querySelectorAll('button')[i].click();
    await q('#scene').decode(); check();
  }
  if(q('h1').innerText!=='EONIA NEXUS'||q('.primary').hash!=='#worlds'||
    document.querySelectorAll('.grid a[href^="https://"]').length!==4||
    !q('nav a[href="vision.html"]')) throw Error('navigation');
  if(q('canvas').width!==document.documentElement.clientWidth*2)
    throw Error('canvas '+q('canvas').width+' / '+document.documentElement.clientWidth);
})().then(()=>done('passed'),e=>done(String(e)));
"""})
            if result != "passed":
                raise RuntimeError(result)
    call(session, method="DELETE")
finally:
    driver.terminate()
    driver.wait()
