import os,json,re,difflib
T,=os.listdir('/input')
b=json.load(open('/input/'+T))
n=set(re.findall(r'\w+',b['request']['query'].lower()))-{'on'}
json.dump([y['id']for y in b['events']if((x:=y['attributes'])and not x['resolved_at']and not x['pinned']and not x['superseded_by']and x['scope'][0]in b['request']['scope']and(a:=[d.lower().split()for d in x['aliases']],r:=x['canonical_name'].split('_'))and(n&set(r)or any(n>=set(d)for d in a)or(a:=set(sum(a,r)))and any(difflib.get_close_matches(i,a,3,.9)for i in n-a))or'city'in n and not x)and b['request']['budget'].get('maxBeliefs',3)>2],open('/output/'+T[:-2]+'out','w'))