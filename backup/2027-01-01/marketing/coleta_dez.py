#!/usr/bin/env python3
# Só leitura: fechamento de dezembro/2026 no Meta. Não imprime token.
import os, json, urllib.request, urllib.parse, sys
T=os.environ.get("META_ADS_READ_TOKEN","")
ACT="act_1356800149540661"
def g(path,**p):
    p["access_token"]=T
    try:
        with urllib.request.urlopen("https://graph.facebook.com/v21.0/"+path+"?"+urllib.parse.urlencode(p),timeout=60) as r: return json.load(r)
    except Exception as e: return {"error":str(e)[:200]}
tr=json.dumps({"since":"2026-12-01","until":"2026-12-31"})
out={"dez_conta":g(ACT+"/insights",time_range=tr,fields="spend"),
"dez_camp":g(ACT+"/insights",level="campaign",time_range=tr,fields="campaign_name,spend,actions",limit=100)}
json.dump(out,open(sys.argv[1],"w"),ensure_ascii=False); print("ok")
