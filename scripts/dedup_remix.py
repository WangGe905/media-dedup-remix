#!/usr/bin/env python3
"""图片/视频去重二创：改造 + pHash相似度自查。"""
import argparse, hashlib, os, subprocess, sys
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw

def phash(path):
    im=Image.open(path).convert('L').resize((8,8))
    px=list(im.getdata()); avg=sum(px)/len(px)
    bits=''.join('1' if p>avg else '0' for p in px)
    return int(bits,2)
def dist(a,b): return bin(a^b).count('1')

def remix_image(src,out,seed=1,w=1080,h=1440):
    im=Image.open(src).convert('RGB')
    if seed%2==0: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    W,H=im.size; tw=int(H*w/h)
    if tw<=W:
        x=int((W-tw)*((seed*37)%70/100)); im=im.crop((x,0,x+tw,H))
    else:
        th=int(W*h/w); y=int((H-th)*0.25); im=im.crop((0,y,W,y+th))
    im=im.resize((w,h),Image.LANCZOS)
    im=ImageEnhance.Color(im).enhance(0.88+0.02*(seed%5))
    im=ImageEnhance.Contrast(im).enhance(1.04)
    im=ImageEnhance.Brightness(im).enhance(0.97)
    r,g,b=im.split()
    if seed%2: r=r.point(lambda v:min(255,int(v*1.04))); b=b.point(lambda v:int(v*0.96))
    else: b=b.point(lambda v:min(255,int(v*1.04))); r=r.point(lambda v:int(v*0.97))
    im=Image.merge('RGB',(r,g,b))
    noise=Image.effect_noise((w,h),18).convert('L')
    im=Image.blend(im,Image.merge('RGB',(noise,noise,noise)),0.04)
    vig=Image.new('L',(w,h),0); ImageDraw.Draw(vig).ellipse((-w//4,-h//4,w+w//4,h+h//4),fill=255)
    vig=vig.filter(ImageFilter.GaussianBlur(160))
    im=Image.composite(im,Image.blend(im,Image.new('RGB',(w,h)),0.35),vig)
    im.save(out,quality=90,exif=b'')
    return out

def remix_video(src,out,seed=1):
    flip='hflip,' if seed%2==0 else ''
    vf=f"{flip}crop=iw*0.94:ih*0.94,eq=saturation=0.92:contrast=1.04:brightness=-0.01,noise=alls=6:allf=t,vignette"
    subprocess.run(['ffmpeg','-y','-i',src,'-vf',vf,'-c:a','copy','-map_metadata','-1',out],check=True,capture_output=True)
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
    ap.add_argument('--seed',type=int,default=1); ap.add_argument('--against',default='')
    a=ap.parse_args()
    if a.src.lower().endswith(('.mp4','.mov','.mkv')): remix_video(a.src,a.out,a.seed)
    else:
        remix_image(a.src,a.out,a.seed)
        print('phash距离 原图vs成品:',dist(phash(a.src),phash(a.out)),'/64')
        if a.against and os.path.isdir(a.against):
            h=phash(a.out)
            for f in sorted(os.listdir(a.against)):
                if f.lower().endswith(('.jpg','.jpeg','.png')):
                    print(' vs',f,dist(h,phash(os.path.join(a.against,f))))
    print('done',a.out)
