"""Render public GitHub metrics and a Pac-Man-inspired contribution animation.
No dependencies. No tokens are written to generated files. Use --placeholder for initial assets.
"""
import argparse
import json
import os
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from art import ASSETS, PALETTES, svg, shell, txt, rect

QUERY = '''query($login: String!) {
  user(login: $login) {
    repositories(privacy: PUBLIC, ownerAffiliations: [OWNER]) { totalCount }
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar { totalContributions weeks { contributionDays { date weekday contributionCount } } }
    }
  }
}'''

def fetch(login, token):
    req=Request('https://api.github.com/graphql',data=json.dumps({'query':QUERY,'variables':{'login':login}}).encode(),headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'ISMA-OS-profile'},method='POST')
    try:
        with urlopen(req,timeout=45) as response: result=json.load(response)
    except HTTPError as e:
        raise RuntimeError(f'GitHub GraphQL HTTP {e.code}; verify token permissions') from None
    if result.get('errors') or not result.get('data',{}).get('user'):
        raise RuntimeError('GitHub GraphQL returned errors: '+str(result.get('errors','user not found')))
    return result['data']['user']

def dashboard(p,user):
    c=user['contributionsCollection'] if user else None
    items=[('PUBLIC REPOS',user['repositories']['totalCount'] if user else '—'),('FOLLOWERS',user['followers']['totalCount'] if user else '—'),('CONTRIBUTIONS',c['contributionCalendar']['totalContributions'] if c else '—'),('COMMITS',c['totalCommitContributions'] if c else '—'),('PULL REQUESTS',c['totalPullRequestContributions'] if c else '—'),('ISSUES',c['totalIssueContributions'] if c else '—')]
    b=shell(p,900,219,'activity monitor  /  GitHub API')
    for i,(label,value) in enumerate(items):
        x=16+(i%3)*294;y=50+(i//3)*70
        b+=rect(x,y,280,61,p['panel'],6)+txt(x+12,y+19,label,p['muted'],11)+txt(x+12,y+48,f'{value:,}' if isinstance(value,int) else value,p['mint'],24,700)
    updated=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC') if user else 'Awaiting first workflow run'
    b+=txt(18,207,'Rolling year for activity  /  '+updated,p['muted'],11)
    return svg(900,219,'GitHub metrics: '+', '.join(f'{k}: {v}' for k,v in items),b)

def arcade(p,user):
    weeks=user['contributionsCollection']['contributionCalendar']['weeks'] if user else []
    n=max(1,len(weeks)); cell=14; x0=(900-(n-1)*cell)//2; y0=65
    b=shell(p,900,202,'arcade  /  contribution quest')
    if not user:
        b+=txt(450,94,'ARCADE OFFLINE',p['gold'],24,700,'text-anchor="middle"')+txt(450,122,'Run the profile workflow to load your real contribution calendar.',p['muted'],13,extra='text-anchor="middle"')
        return svg(900,202,'Arcade awaits first workflow run',b)
    # Path visits all seven days in each column, snaking left to right.
    coords=[(col,row) for col in range(n) for row in (range(7) if col%2==0 else range(6,-1,-1))]
    index={pt:i for i,pt in enumerate(coords)}
    pos=lambda col,row:(x0+col*cell,y0+row*cell)
    # CSS fade on each active cell at the corresponding route step. No JavaScript.
    duration=max(12,len(coords)*.105)
    peak=max((d['contributionCount'] for w in weeks for d in w['contributionDays']),default=1) or 1
    css='@keyframes eat{0%{opacity:1}100%{opacity:0}}@keyframes chomp{50%{opacity:0}}.mouth{animation:chomp .22s steps(1) infinite}@media(prefers-reduced-motion:reduce){.pellet{animation:none!important}.runner{display:none}}'
    for col,w in enumerate(weeks):
        for day in w['contributionDays']:
            row=day['weekday']; x,y=pos(col,row); count=day['contributionCount']
            b+=rect(x-5,y-5,10,10,p['empty'],2)
            if count:
                level=min(3,int((count-1)*4/peak)); when=index[col,row]/max(1,len(coords)-1)*98
                # per-cell animation holds the real activity level until Pac-Man reaches it.
                key=f'e{col}_{row}'; css+=f'@keyframes {key}{{0%,{when:.4f}%{{opacity:1}}{min(98.2,when+.2):.4f}%,99%{{opacity:0}}100%{{opacity:1}}}}'
                b+=rect(x-5,y-5,10,10,p['levels'][level],2,f'class="pellet" style="animation:{key} {duration:.3f}s linear infinite"')
    points=[pos(*pt) for pt in coords]
    path='M'+' L'.join(f'{x} {y}' for x,y in points)
    b+=f'''<g class="runner"><g><circle r="6.8" fill="#e9b949"/><path class="mouth" d="M0 0L8 -4V4Z" fill="{p['bg']}"/><circle cx="1" cy="-3" r=".9" fill="#172028"/><animateMotion path="{path}" dur="{duration:.3f}s" repeatCount="indefinite" rotate="auto" calcMode="linear" keyPoints="0;1;1" keyTimes="0;0.98;1"/></g></g>'''
    total=user['contributionsCollection']['contributionCalendar']['totalContributions']
    b+=txt(20,179,f'SCORE: {total:,} contributions',p['gold'],13,700)+txt(880,179,'AUTOPLAY  /  NO CONTROLLER REQUIRED',p['muted'],10,extra='text-anchor="end"')
    return svg(900,202,f'Pac-Man-style animated contribution calendar, {total} contributions',b,css)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--login',default='Isma-Andri');parser.add_argument('--placeholder',action='store_true');args=parser.parse_args()
    token=os.environ.get('GITHUB_TOKEN')
    if not args.placeholder and not token: parser.error('Set GITHUB_TOKEN or use --placeholder')
    user=None if args.placeholder else fetch(args.login,token)
    ASSETS.mkdir(exist_ok=True)
    for theme,p in PALETTES.items():
        for name,data in [('stats',dashboard(p,user)),('pacman',arcade(p,user))]:
            (ASSETS/f'{name}-{theme}.svg').write_text(data,encoding='utf-8')

if __name__=='__main__': main()
