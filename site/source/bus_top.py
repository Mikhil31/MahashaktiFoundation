"""Renders the bus from straight above, nose down, on a transparent background.  python bus_top.py OUT.png   (Python 3.13 with bpy)"""
import sys,os,math
OUT=os.path.abspath(sys.argv[1]); src=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../bus/source')); os.chdir(src); sys.argv=['bus.py','steer=0','hl=3','cab=5']
exec(compile(open('bus.py',encoding='utf-8').read().split('\n# ground\n')[0],'bus.py','exec'))
import bpy
q=sc.ray_cast(bpy.context.evaluated_depsgraph_get(),Vector((0,2.6,12)),Vector((0,0,-1)))[1]
decal('icon.png',1.7,1.7,(0,2.6,q.z+.03),(0,0,0))   # emblem on the roof
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(1,.95,.88,1); b.inputs[1].default_value=.75
L=bpy.data.lights.new('s','SUN'); L.energy=2.6; L.angle=.15; L.color=(1,.88,.72); S=bpy.data.objects.new('s',L); sc.collection.objects.link(S); S.rotation_euler=(math.radians(-38),math.radians(-30),0)
C=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(C); sc.camera=C; C.data.type='ORTHO'; C.data.sensor_fit='VERTICAL'; C.data.ortho_scale=14; C.location=(0,0,60)
sc.render.engine='CYCLES'; y=sc.cycles; y.samples=64; y.use_denoising=True; sc.render.film_transparent=True; sc.render.resolution_x=360; sc.render.resolution_y=1260; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.7
sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)
