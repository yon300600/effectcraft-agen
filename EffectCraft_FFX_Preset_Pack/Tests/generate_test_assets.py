#!/usr/bin/env python3
"""Generate a deterministic 24-frame motion test sequence without third-party packages."""
import pathlib, struct, zlib
OUT=pathlib.Path(__file__).resolve().parents[1]/'Tests'/'TestAssets'
OUT.mkdir(parents=True,exist_ok=True)
W,H=320,180

def png(path,pixels):
    def chunk(kind,data): return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
    raw=b''.join(b'\0'+pixels[y*W*4:(y+1)*W*4] for y in range(H))
    data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
    path.write_bytes(data)
for frame in range(24):
    px=bytearray(W*H*4)
    x=int(18+frame*8.5); y=int(87+34*((frame%12)/11 if frame<12 else (12-frame)/11))
    for yy in range(H):
        for xx in range(W):
            i=(yy*W+xx)*4
            # Background crosshatch grid provides edges for optical-flow inspection.
            grid=xx%32<1 or yy%30<1
            px[i:i+4]=bytes((23,29,45,255) if grid else (10,14,24,255))
            if (xx-x)**2+(yy-y)**2<=18**2: px[i:i+4]=bytes((255,145,42,255))
            if abs(xx-(W-x))<=2 and abs(yy-(H-y))<=2: px[i:i+4]=bytes((70,220,255,255))
    png(OUT/f'moving_{frame+1:04d}.png',px)
print(f'generated 24 deterministic {W}x{H} frames at {OUT}')
