"""Read-only access to Hadi Photography's Google Analytics 4 and Search Console.
Key: secrets/google-reader.json (git-ignored). Usage: .venv/bin/python tools/google_data.py check"""
import os, sys, json, datetime as dt
from google.oauth2 import service_account
from google.auth.transport.requests import AuthorizedSession

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = os.path.join(ROOT, 'secrets', 'google-reader.json')
GA_PROPERTY = '313308193'
GSC_SITE = 'https://www.hadiphotographylondon.com/'
SCOPES = ['https://www.googleapis.com/auth/analytics.readonly',
          'https://www.googleapis.com/auth/webmasters.readonly']

def session():
    return AuthorizedSession(service_account.Credentials.from_service_account_file(KEY, scopes=SCOPES))

def ga(s, body):
    r = s.post(f'https://analyticsdata.googleapis.com/v1beta/properties/{GA_PROPERTY}:runReport', json=body)
    r.raise_for_status(); return r.json()

def gsc(s, body):
    from urllib.parse import quote; site = quote(GSC_SITE, safe='')
    r = s.post(f'https://www.googleapis.com/webmasters/v3/sites/{site}/searchAnalytics/query', json=body)
    r.raise_for_status(); return r.json()

if __name__ == '__main__':
    s = session()
    end = dt.date.today() - dt.timedelta(days=3); start = end - dt.timedelta(days=27)
    g = ga(s, {'dateRanges': [{'startDate': '28daysAgo', 'endDate': 'yesterday'}],
               'metrics': [{'name': 'activeUsers'}, {'name': 'sessions'}]})
    print('GA4 last 28 days:', [m['value'] for m in g['rows'][0]['metricValues']] if g.get('rows') else 'no rows')
    q = gsc(s, {'startDate': str(start), 'endDate': str(end)})
    print('GSC', start, '->', end, ':', q.get('rows', [{}])[0])
