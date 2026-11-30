import json,urllib.request,base64,sys
D,gid,vid=sys.argv[1],sys.argv[2],sys.argv[3]
d=json.load(open(f'{D}/guiones/guiones/{gid}.json'))
st=json.loads(d.get('json') or d['data']['json'])
texts=[e['texto'].replace('*','').strip() for e in st['escenas']]
full=' '.join(texts)
body=json.dumps({'text':full,'model_id':'eleven_multilingual_v2','language_code':'es','voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.3,'use_speaker_boost':True}}).encode()
req=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128',data=body,headers={'Content-Type':'application/json','xi-api-key':'proxy-injected'})
try:res=json.load(urllib.request.urlopen(req,timeout=180))
except urllib.error.HTTPError as e:print('HTTP',e.code,e.read()[:400].decode());sys.exit(1)
open(f'{D}/narr/voces/{gid}.mp3','wb').write(base64.b64decode(res['audio_base64']))
json.dump({'texts':texts,'full':full,'al':res['alignment']},open(f'{D}/narr/{gid}_raw.json','w'),ensure_ascii=False)
print('ok chars',len(res['alignment']['characters']),'text',len(full),'end',res['alignment']['character_end_times_seconds'][-1])
