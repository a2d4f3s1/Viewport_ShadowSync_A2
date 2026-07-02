"""Core sync logic for ViewportShadowSyncA2 (no bpy.types classes)."""
from mathutils import Vector

# GUI verification: if the viewport shadow points the wrong way after "Sync",
# flip this single constant to -1.0. Nothing else needs to change.
LIGHT_DIR_SIGN = 1.0

_EPSILON = 1e-5


def light_direction_from_object(obj):
    """scene.display.light_direction value for the light's world orientation.

    The stored property is not plain world space: Workbench (see
    workbench_shadow.cc, ShadowPass::init) converts it with
    swap(y, z) then * (-1, 1, -1), so the engine-side world direction is
    E = (-L.x, L.z, -L.y). Inverting that mapping for a world-space travel
    direction d (light local -Z) gives L = (-d.x, -d.z, d.y).
    """
    d = obj.matrix_world.to_quaternion() @ Vector((0.0, 0.0, -1.0))
    d = (LIGHT_DIR_SIGN * d).normalized()
    return Vector((-d.x, -d.z, d.y))


def sync_scene(scene):
    """Write the target light's direction into scene.display.light_direction.

    Epsilon-guarded: returns True only if a write happened. The guard is what
    terminates the write -> depsgraph update -> handler chain.
    """
    settings = getattr(scene, "viewport_shadow_sync_a2", None)
    if settings is None:
        return False
    obj = settings.target_light
    if obj is None:
        return False
    d = light_direction_from_object(obj)
    cur = Vector(scene.display.light_direction)
    if (cur - d).length < _EPSILON:
        return False
    scene.display.light_direction = d
    return True
