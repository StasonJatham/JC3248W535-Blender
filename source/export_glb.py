"""Run in a disposable background session after loading the saved .blend."""
from pathlib import Path
import bpy

scene = bpy.context.scene
scale = scene.unit_settings.scale_length
assert abs(scale - 0.001) < 1e-8
for obj in scene.objects:
    if obj.type == 'MESH':
        assert obj.parent is None
        obj.location *= scale
        obj.scale *= scale
scene.unit_settings.scale_length = 1
bpy.ops.export_scene.gltf(
    filepath=str(Path(bpy.data.filepath).with_suffix('.glb')),
    export_apply=True, export_cameras=False, export_lights=False,
)
