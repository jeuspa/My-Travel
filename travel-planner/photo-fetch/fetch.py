import json,sys,time,urllib.request,urllib.parse,re,os,html
UA="PersonalTravelPlanner/1.0 (non-commercial personal app)"
OUT=sys.argv[2]; Q=json.load(open(sys.argv[1]))
only=sys.argv[3].split(",") if len(sys.argv)>3 else None
OK=("CC0","Public domain","CC BY","CC-BY")
def get(url,binary=False):
    for i in range(6):
        try:
            r=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=60)
            d=r.read(); return d if binary else json.loads(d)
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(int(e.headers.get("retry-after") or 20)+3); continue
            raise
    raise Exception("rate limited")
def strip(s): return html.unescape(re.sub("<[^>]+>","",s or "")).strip()
res=json.load(open(OUT+"/meta.json")) if os.path.exists(OUT+"/meta.json") else {}
for pid,q in Q.items():
    if only and pid not in only: continue
    if pid in res: continue
    url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrsearch":q+" filetype:bitmap","gsrnamespace":6,"gsrlimit":15,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":1280,"iiextmetadatafilter":"LicenseShortName|Artist"})
    try: d=get(url)
    except Exception as e: print(pid,"ERR",e,flush=True); continue
    pages=sorted(d.get("query",{}).get("pages",{}).values(),key=lambda p:p.get("index",99))
    pick=None
    for p in pages:
        ii=p["imageinfo"][0]; m=ii.get("extmetadata",{})
        lic=strip(m.get("LicenseShortName",{}).get("value",""))
        if not lic.startswith(OK): continue
        w,h=ii["width"],ii["height"]
        if w<1600 or not (1.3<=w/h<=2.2): continue
        pick=(p,ii,lic,strip(m.get("Artist",{}).get("value","")))
        break
    if not pick: print(pid,"NO PICK",flush=True); time.sleep(8); continue
    p,ii,lic,artist=pick
    time.sleep(4)
    try: img=get(ii["thumburl"].split("?")[0].replace("//thumb.wikimedia.org/","//upload.wikimedia.org/"),binary=True)
    except Exception as e: print(pid,"IMGERR",ii["thumburl"],e,flush=True); continue
    open(f"{OUT}/{pid}.jpg","wb").write(img)
    artist=re.sub(r"\s+"," ",artist)[:60]
    res[pid]={"title":p["title"],"page":ii["descriptionurl"],"license":lic,"artist":artist,"bytes":len(img)}
    json.dump(res,open(OUT+"/meta.json","w"),ensure_ascii=False,indent=1)
    print(pid,p["title"],lic,artist,len(img),flush=True)
    time.sleep(15)
