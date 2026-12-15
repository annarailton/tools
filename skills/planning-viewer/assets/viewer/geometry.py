"""Small face builder for the standalone comparison viewer. Coordinates in metres."""
from math import pi, cos, sin, isfinite
from html import escape
from pathlib import Path
import json
from urllib.parse import urlsplit

class Model:
    def __init__(self):
        self.faces = {k: [] for k in ('common', 'existing', 'proposed')}
        self.layer = 'common'

    def face(self, points, colour, edge=True, changed=False):
        p = [[round(t, 4) for t in v] for v in points]
        assert all(len(v)==3 and all(map(isfinite,v)) for v in p)
        assert len(set(map(tuple,p))) == len(p) >= 3, p
        rgb = list(bytes.fromhex(colour))
        assert len(rgb)==3
        self.faces[self.layer].append([p,rgb,int(edge),int(changed)])

    def flat(self,x,y,X,Y,z,c,edge=False,hot=False):
        self.face([(x,y,z),(X,y,z),(X,Y,z),(x,Y,z)],c,edge,hot)

    def box(self,x,y,X,Y,z,H,c,edge=True,hot=False):
        assert x<X and y<Y and z<H
        rect=[(x,y),(X,y),(X,Y),(x,Y)]
        for (a,b),(d,e) in zip(rect,rect[1:]+rect[:1]):
            self.face([(a,b,z),(d,e,z),(d,e,H),(a,b,H)],c,edge,hot)
        self.flat(x,y,X,Y,H,c,edge,hot)
        if z>0:
            self.flat(x,y,X,Y,z,c,False,hot)

    def wall(self,side,plane):
        return Wall(self,side,plane)

    def export(self,path,metadata,**scene):
        template = Path(__file__).with_name('viewer.html').read_text(encoding='utf8')
        url = metadata.get('url', '')
        if url:
            link = urlsplit(url)
            if link.scheme not in ('https', 'http') or not link.hostname:
                raise ValueError('Use a public HTTP(S) drawings URL or leave it empty')
            credit = f'Unofficial model based on the <a href="{escape(url)}">planning application drawings</a>.'
        else:
            credit = escape(metadata.get('credit', 'Unofficial model based on the supplied drawings.'))
        template = template.replace('{{credit}}', credit)
        for key,value in metadata.items():
            template=template.replace('{{'+key+'}}',escape(value))
        data=json.dumps(dict(self.faces,**scene),separators=(',',':')).replace('<','\\u003c')
        html=template.replace('{{geometry}}',data)
        assert '{{' not in html
        Path(path).write_text(html,encoding='utf8')

class Wall:
    """Local horizontal coordinate increases east for N/S, north for W/E."""
    def __init__(self,model,side,plane):
        self.model,self.side,self.plane=model,side,plane

    def point(self,u,z,offset=0):
        d=self.plane+(offset if self.side in 'EN' else -offset)
        return (u,d,z) if self.side in 'NS' else (d,u,z)

    def poly(self,points,c,d=0,edge=True,hot=False):
        self.model.face([self.point(u,z,d) for u,z in points],c,edge,hot)

    def rect(self,a,b,z,H,c,d=.01,edge=False,hot=False):
        self.poly([(a,z),(b,z),(b,H),(a,H)],c,d,edge,hot)

    def disc(self,u,z,r,c,d,hot=False):
        self.poly([(u+r*cos(i*pi/20),z+r*sin(i*pi/20)) for i in range(40)],c,d,False,hot)
