"""Build a fail-closed, deployable Worker config using the app signing settings."""
import json
import os
import re
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEPLOY = ROOT / 'deploy/photomap'
def settings():
    primary = os.getenv('PINSHOT_MAP_DOMAIN', '')
    backup = os.getenv('PINSHOT_MAP_OPEN_DOMAIN', '')
    app_id = os.getenv('PINSHOT_MAP_APP_ID', '')
    live = os.getenv('PINSHOT_MAP_LIVE','0')
    if not any((primary, backup, app_id)) and live=='0':
        return {}
    for host in [primary] + ([backup] if backup else []):
        if (not re.fullmatch(r'(?=.{4,253}$)(?:(?!-)[a-z0-9-]{1,63}(?<!-)\.)+[a-z]{2,63}',host)
            or re.search(r'(^|\.)(example\.(org|com|net)|invalid|test|localhost|local|example)$',host)):
            raise ValueError('Expected controlled production hostnames without URL components')
    if backup == primary or not re.fullmatch(r'[A-Z0-9]{10}\.com\.robin\.gpsimage',app_id) or live not in ('0','1'):
        raise ValueError('Check signed PINSHOT_MAP_APP_ID, distinct hosts and PINSHOT_MAP_LIVE')
    env = dict(PINSHOT_MAP_DOMAIN=primary,PINSHOT_MAP_OPEN_DOMAIN=backup,PINSHOT_MAP_APP_ID=app_id,PINSHOT_MAP_LIVE=live)
    if campaign := os.getenv('PINSHOT_MAP_CAMPAIGN'):
        if campaign!='photomap':
            raise ValueError('Only the registered photomap campaign is supported')
        env['PINSHOT_MAP_CAMPAIGN']=campaign
    if page := os.getenv('PINSHOT_MAP_PPID'):
        env['PINSHOT_MAP_PPID']=str(uuid.UUID(page))
    return env

def main():
    env=settings()
    if not env:
        raise SystemExit('No host or signed identifier configured. Deployment stopped.')
    hosts=[env[key] for key in ['PINSHOT_MAP_DOMAIN','PINSHOT_MAP_OPEN_DOMAIN'] if env[key]]
    base=(DEPLOY/'wrangler.toml').read_text().strip()
    routes='routes = [\n'+''.join('  { pattern = "'+host+'", custom_domain = true },\n' for host in hosts)+']'
    config = base + '\n\n' + routes + '\n\n[vars]\n' + ''.join(k+' = '+json.dumps(v)+'\n' for k,v in env.items())
    path=DEPLOY/'wrangler.live.toml'
    path.write_text(config)
    print('Wrote',path,'for',', '.join(hosts),'(no deployment performed)')

if __name__=='__main__':main()
