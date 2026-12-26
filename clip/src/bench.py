import sys,time; import refs; from core import *
n=sys.argv[1]; reset(1280,720,8); refs.S[n]()
for i in range(3): t=time.time(); bpy.context.scene.frame_set(i); render('/tmp/claude-0/s/511736206052/scratchpad/b.png'); print('T',n,time.time()-t)
