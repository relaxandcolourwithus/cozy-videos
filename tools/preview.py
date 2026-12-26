import numpy as np, cairocffi as cairo, cv2, time
from scene import *
t=time.time()
bg=static_background(); lines=line_layer(); lm=label_map(); glow=glow_surface()
print('static',time.time()-t)
col=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
a=np.ndarray((H,W,4),np.uint8,col.get_data())
for i,(n,fn,c,sh,d) in enumerate(REGIONS):
    m=lm==i+1; r,g,b=hexc(c); a[m]=[int(b*255),int(g*255),int(r*255),255]
col.mark_dirty()
f=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); cc=cairo.Context(f)
cc.set_source_surface(bg); cc.paint()
cc.set_operator(cairo.OPERATOR_MULTIPLY); cc.set_source_surface(col); cc.paint_with_alpha(0.9)
cc.set_operator(cairo.OPERATOR_OVER); cc.set_source_surface(lines); cc.paint()
cc.set_source_surface(glow); cc.paint()
draw_candle_flame(cc,0,1)
draw_marker(cc,*to_screen(420,800),0.75,hexc('#8fb4a1'))
f.write_to_png('full.png')
